package main

import (
	"bytes"
	"context"
	"crypto/pbkdf2"
	"crypto/rand"
	"crypto/sha256"
	"crypto/subtle"
	"encoding/base64"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net"
	"net/http"
	"regexp"
	"strconv"
	"strings"
	"sync"
	"time"
	"unicode/utf8"

	"github.com/jackc/pgx/v5"
)

// Accounts are optional. A guest's progress belongs to a random learner id
// kept in the browser. Creating an account puts a username and password on
// that id: from then on it only answers to a signed-in browser (see guard),
// and the same progress opens on any device.

const (
	sessionCookie = "academy_session"
	sessionTime   = 30 * 24 * time.Hour
	hashRounds    = 600_000
	minPassword   = 8
	maxPassword   = 128
)

var usernameRe = regexp.MustCompile(`^[a-z0-9][a-z0-9_.-]{2,23}$`)

var (
	errTaken      = errors.New("this username is taken")
	errHasAccount = errors.New("this progress already belongs to an account")
	errSuspended  = errors.New("this account is suspended. Ask the people who run this site")
	errBadLogin   = errors.New("the username or password isn't right")
)

func (a *API) accountRoutes(mux *http.ServeMux) {
	mux.HandleFunc("GET /api/auth/session", a.getSession)
	mux.HandleFunc("POST /api/auth/signup", a.signUp)
	mux.HandleFunc("POST /api/auth/signin", a.signIn)
	mux.HandleFunc("POST /api/auth/signout", a.signOut)
	mux.HandleFunc("POST /api/auth/password", a.changePassword)
}

// ---------- Passwords ----------

// hashPassword returns "pbkdf2-sha256$rounds$salt$hash".
func hashPassword(pw string) (string, error) {
	salt := make([]byte, 16)
	rand.Read(salt)
	key, err := pbkdf2.Key(sha256.New, pw, salt, hashRounds, 32)
	if err != nil {
		return "", err
	}
	b := base64.RawStdEncoding.EncodeToString
	return fmt.Sprintf("pbkdf2-sha256$%d$%s$%s", hashRounds, b(salt), b(key)), nil
}

func checkPassword(stored, pw string) bool {
	p := strings.Split(stored, "$")
	if len(p) != 4 {
		return false
	}
	rounds, err := strconv.Atoi(p[1])
	salt, err1 := base64.RawStdEncoding.DecodeString(p[2])
	want, err2 := base64.RawStdEncoding.DecodeString(p[3])
	if err != nil || err1 != nil || err2 != nil {
		return false
	}
	got, err := pbkdf2.Key(sha256.New, pw, salt, rounds, len(want))
	return err == nil && subtle.ConstantTimeCompare(got, want) == 1
}

// Checked when the username doesn't exist, so that both cases take as long.
var nobody = sync.OnceValue(func() string { h, _ := hashPassword("nobody"); return h })

func passwordProblem(pw string) string {
	if n := utf8.RuneCountInString(pw); n < minPassword || len(pw) > maxPassword {
		return fmt.Sprintf("use a password of at least %d characters", minPassword)
	}
	return ""
}

// ---------- Guessing limits ----------

// attempts counts tries per key in a time window, in memory.
type attempts struct {
	mu     sync.Mutex
	window time.Duration
	seen   map[string][]time.Time
}

// over reports whether key has used up its tries; add counts one more.
func (t *attempts) over(key string, limit int) bool {
	t.mu.Lock()
	defer t.mu.Unlock()
	return len(t.recent(key)) >= limit
}

func (t *attempts) add(key string) {
	t.mu.Lock()
	defer t.mu.Unlock()
	if t.seen == nil {
		t.seen = map[string][]time.Time{}
	}
	if len(t.seen) > 10_000 { // forget old keys rather than grow for ever
		for k := range t.seen {
			t.recent(k)
		}
	}
	t.seen[key] = append(t.recent(key), time.Now())
}

func (t *attempts) recent(key string) []time.Time {
	list := t.seen[key]
	for len(list) > 0 && time.Since(list[0]) > t.window {
		list = list[1:]
	}
	if len(list) == 0 {
		delete(t.seen, key)
		return nil
	}
	t.seen[key] = list
	return list
}

func clientIP(r *http.Request) string {
	host, _, err := net.SplitHostPort(r.RemoteAddr)
	if err != nil {
		return r.RemoteAddr
	}
	return host
}

// ---------- Sessions ----------

func tokenHash(token string) []byte { h := sha256.Sum256([]byte(token)); return h[:] }

// startSession saves a new session and sends its cookie. Only a hash of the
// token is stored, so a copy of the database can't be used to sign in.
func (a *API) startSession(cx context.Context, w http.ResponseWriter, r *http.Request, learner string) error {
	token := rand.Text() + rand.Text()
	if _, err := a.pg.pool.Exec(cx, `DELETE FROM sessions WHERE expires_at < now()`); err != nil {
		return err
	}
	if _, err := a.pg.pool.Exec(cx, `INSERT INTO sessions (token_hash, learner_id, expires_at) VALUES ($1, $2, $3)`,
		tokenHash(token), learner, time.Now().Add(sessionTime)); err != nil {
		return err
	}
	setSessionCookie(w, r, token, int(sessionTime.Seconds()))
	return nil
}

func setSessionCookie(w http.ResponseWriter, r *http.Request, token string, age int) {
	http.SetCookie(w, &http.Cookie{Name: sessionCookie, Value: token, Path: "/", MaxAge: age, HttpOnly: true,
		SameSite: http.SameSiteLaxMode, Secure: r.TLS != nil || r.Header.Get("X-Forwarded-Proto") == "https"})
}

type sessionAccount struct{ Learner, Username, Role string }

// session returns the account signed in on this browser, or an empty one.
func (a *API) session(r *http.Request) (me sessionAccount, err error) {
	c, err := r.Cookie(sessionCookie)
	if err != nil || c.Value == "" {
		return me, nil
	}
	cx, cancel := ctx()
	defer cancel()
	err = a.pg.pool.QueryRow(cx, `SELECT a.learner_id, a.username, a.role FROM sessions s JOIN accounts a USING (learner_id)
		WHERE s.token_hash = $1 AND s.expires_at > now() AND a.suspended_at IS NULL`, tokenHash(c.Value)).Scan(&me.Learner, &me.Username, &me.Role)
	if errors.Is(err, pgx.ErrNoRows) {
		return sessionAccount{}, nil
	}
	return me, err
}

// guard protects the progress of learners who have an account: a request that
// names their learner id must come from a browser signed in to that account.
func (a *API) guard(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if a.pg == nil || !strings.HasPrefix(r.URL.Path, "/api/") {
			next.ServeHTTP(w, r)
			return
		}
		var ids []string
		add := func(id string) {
			if idRe.MatchString(id) {
				ids = append(ids, id)
			}
		}
		add(r.URL.Query().Get("learner"))
		if rest, ok := strings.CutPrefix(r.URL.Path, "/api/learners/"); ok {
			id, _, _ := strings.Cut(rest, "/")
			add(id)
		}
		if r.Method != http.MethodGet && r.Method != http.MethodHead && r.Body != nil {
			const limit = 1 << 20 // more than any request here may hold
			b, err := io.ReadAll(http.MaxBytesReader(w, r.Body, limit))
			if err != nil {
				writeErr(w, http.StatusRequestEntityTooLarge, "the request is too large")
				return
			}
			r.Body = io.NopCloser(bytes.NewReader(b))
			var body struct {
				Learner string `json:"learner"`
			}
			_ = json.NewDecoder(bytes.NewReader(b)).Decode(&body) // the handler reports bad JSON
			add(body.Learner)
		}
		if len(ids) > 0 {
			cx, cancel := ctx()
			var owned []string
			err := a.pg.pool.QueryRow(cx, `SELECT coalesce(array_agg(learner_id), '{}') FROM accounts WHERE learner_id = ANY($1)`, ids).Scan(&owned)
			cancel()
			if err != nil {
				a.fail(w, err)
				return
			}
			if len(owned) > 0 {
				me, err := a.session(r)
				if err != nil {
					a.fail(w, err)
					return
				}
				for _, id := range owned {
					if id != me.Learner {
						writeJSON(w, http.StatusUnauthorized, map[string]any{"error": "sign in to open this progress", "signIn": true})
						return
					}
				}
			}
		}
		next.ServeHTTP(w, r)
	})
}

// ---------- Handlers ----------

type credentials struct {
	Username string `json:"username"`
	Password string `json:"password"`
	Learner  string `json:"learner,omitempty"`
}

func (c *credentials) clean() { c.Username = strings.ToLower(strings.TrimSpace(c.Username)) }

func (a *API) getSession(w http.ResponseWriter, r *http.Request) {
	if a.pg == nil {
		writeJSON(w, http.StatusOK, map[string]any{"account": nil})
		return
	}
	me, err := a.session(r)
	if err != nil {
		a.fail(w, err)
		return
	}
	w.Header().Set("Cache-Control", "no-store")
	if me.Learner == "" {
		writeJSON(w, http.StatusOK, map[string]any{"account": nil})
		return
	}
	writeSession(w, me)
}

func writeSession(w http.ResponseWriter, me sessionAccount) {
	writeJSON(w, http.StatusOK, map[string]any{"account": map[string]string{"username": me.Username, "role": me.Role}, "learner": me.Learner})
}

func (a *API) signUp(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	var c credentials
	if !readJSON(w, r, &c) {
		return
	}
	c.clean()
	switch {
	case !idRe.MatchString(c.Learner):
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	case !usernameRe.MatchString(c.Username):
		writeErr(w, http.StatusBadRequest, "use 3 to 24 letters, numbers, dots, dashes or underscores for the username")
		return
	}
	if p := passwordProblem(c.Password); p != "" {
		writeErr(w, http.StatusBadRequest, p)
		return
	}
	key := "signup " + clientIP(r)
	if a.tries.over(key, 10) {
		writeErr(w, http.StatusTooManyRequests, "too many tries. Wait 15 minutes, then try again")
		return
	}
	a.tries.add(key)
	hash, err := hashPassword(c.Password)
	if err != nil {
		a.fail(w, err)
		return
	}
	cx, cancel := ctx()
	defer cancel()
	err = pgx.BeginFunc(cx, a.pg.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `INSERT INTO learners (id) VALUES ($1) ON CONFLICT DO NOTHING`, c.Learner); err != nil {
			return err
		}
		tag, err := tx.Exec(cx, `INSERT INTO accounts (learner_id, username, password) VALUES ($1, $2, $3) ON CONFLICT DO NOTHING`, c.Learner, c.Username, hash)
		if err != nil || tag.RowsAffected() == 1 {
			return err
		}
		var has bool
		if err := tx.QueryRow(cx, `SELECT EXISTS (SELECT 1 FROM accounts WHERE learner_id = $1)`, c.Learner).Scan(&has); err != nil {
			return err
		}
		if has {
			return errHasAccount
		}
		return errTaken
	})
	switch {
	case errors.Is(err, errTaken), errors.Is(err, errHasAccount):
		writeErr(w, http.StatusConflict, err.Error())
		return
	case err == nil:
		err = a.startSession(cx, w, r, c.Learner)
	}
	if err != nil {
		a.fail(w, err)
		return
	}
	writeSession(w, sessionAccount{c.Learner, c.Username, RoleStudent})
}

// verify checks a password, with a limit on wrong tries for each username and
// for each address. It writes the answer itself when the sign-in fails.
func (a *API) verify(w http.ResponseWriter, r *http.Request, username, pw string) (me sessionAccount, ok bool) {
	ip := clientIP(r)
	user, addr := "user "+username+" "+ip, "ip "+ip
	if a.tries.over(user, 8) || a.tries.over(addr, 40) {
		writeErr(w, http.StatusTooManyRequests, "too many tries. Wait 15 minutes, then try again")
		return me, false
	}
	cx, cancel := ctx()
	defer cancel()
	hash, suspended := nobody(), false
	err := a.pg.pool.QueryRow(cx, `SELECT learner_id, username, role, password, suspended_at IS NOT NULL FROM accounts WHERE username = $1`, username).
		Scan(&me.Learner, &me.Username, &me.Role, &hash, &suspended)
	if err != nil && !errors.Is(err, pgx.ErrNoRows) {
		a.fail(w, err)
		return me, false
	}
	if len(pw) > maxPassword || !checkPassword(hash, pw) || me.Learner == "" {
		a.tries.add(user)
		a.tries.add(addr)
		writeErr(w, http.StatusForbidden, errBadLogin.Error())
		return me, false
	}
	if suspended { // said only to someone who knows the password
		writeErr(w, http.StatusForbidden, errSuspended.Error())
		return me, false
	}
	return me, true
}

func (a *API) signIn(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	var c credentials
	if !readJSON(w, r, &c) {
		return
	}
	c.clean()
	me, ok := a.verify(w, r, c.Username, c.Password)
	if !ok {
		return
	}
	cx, cancel := ctx()
	defer cancel()
	if err := a.startSession(cx, w, r, me.Learner); err != nil {
		a.fail(w, err)
		return
	}
	writeSession(w, me)
}

func (a *API) signOut(w http.ResponseWriter, r *http.Request) {
	if c, err := r.Cookie(sessionCookie); err == nil && a.pg != nil {
		cx, cancel := ctx()
		defer cancel()
		if _, err := a.pg.pool.Exec(cx, `DELETE FROM sessions WHERE token_hash = $1`, tokenHash(c.Value)); err != nil {
			a.fail(w, err)
			return
		}
	}
	setSessionCookie(w, r, "", -1)
	writeJSON(w, http.StatusOK, map[string]any{"account": nil})
}

// changePassword also signs the account out everywhere else.
func (a *API) changePassword(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	var body struct {
		Current string `json:"current"`
		Next    string `json:"next"`
	}
	if !readJSON(w, r, &body) {
		return
	}
	me, err := a.session(r)
	if err != nil {
		a.fail(w, err)
		return
	}
	if me.Learner == "" {
		writeErr(w, http.StatusUnauthorized, "sign in first")
		return
	}
	if p := passwordProblem(body.Next); p != "" {
		writeErr(w, http.StatusBadRequest, p)
		return
	}
	if _, ok := a.verify(w, r, me.Username, body.Current); !ok {
		return
	}
	hash, err := hashPassword(body.Next)
	if err != nil {
		a.fail(w, err)
		return
	}
	cx, cancel := ctx()
	defer cancel()
	err = pgx.BeginFunc(cx, a.pg.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `UPDATE accounts SET password = $2 WHERE learner_id = $1`, me.Learner, hash); err != nil {
			return err
		}
		_, err := tx.Exec(cx, `DELETE FROM sessions WHERE learner_id = $1`, me.Learner)
		return err
	})
	if err == nil {
		err = a.startSession(cx, w, r, me.Learner)
	}
	if err != nil {
		a.fail(w, err)
		return
	}
	writeSession(w, me)
}
