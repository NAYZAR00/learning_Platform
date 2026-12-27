package main

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"net/http"
	"slices"
	"strconv"
	"strings"
	"time"
	"unicode/utf8"

	"github.com/jackc/pgx/v5"
)

// Administration. An account is a student, an instructor or an admin.
// Instructors read submissions and numbers; admins also manage accounts and
// announcements. The role is read from the database on every request, so a
// change works at once. The first admin is made on the server itself, with
// `./airoadmap -make-admin <username>`; no web page can do it.
//
// Guests are known only by a learner id that opens their progress, so no
// answer here ever contains a learner id.

const (
	RoleStudent    = "student"
	RoleInstructor = "instructor"
	RoleAdmin      = "admin"
	adminPage      = 20
	maxFeedback    = 2000
	adminLock      = 7301 // held while roles change, so two admins can't remove each other
)

var roles = []string{RoleStudent, RoleInstructor, RoleAdmin}

func (a *API) adminRoutes(mux *http.ServeMux) {
	staff, admin := []string{RoleInstructor, RoleAdmin}, []string{RoleAdmin}
	mux.HandleFunc("GET /api/admin/overview", a.allow(staff, a.adminOverview))
	mux.HandleFunc("GET /api/admin/submissions", a.allow(staff, a.adminSubmissions))
	mux.HandleFunc("GET /api/admin/submissions/{id}", a.allow(staff, a.adminSubmission))
	mux.HandleFunc("PUT /api/admin/submissions/{id}/review", a.allow(staff, a.adminReview))
	mux.HandleFunc("GET /api/admin/users", a.allow(admin, a.adminUsers))
	mux.HandleFunc("PATCH /api/admin/users/{name}", a.allow(admin, a.adminPatchUser))
	mux.HandleFunc("GET /api/admin/announcements", a.allow(admin, a.adminAnnouncements))
	mux.HandleFunc("POST /api/admin/announcements", a.allow(admin, a.adminAnnounce))
	mux.HandleFunc("DELETE /api/admin/announcements/{id}", a.allow(admin, a.adminUnannounce))
	mux.HandleFunc("GET /api/admin/log", a.allow(admin, a.adminLog))
}

type staffHandler func(w http.ResponseWriter, r *http.Request, me sessionAccount)

// allow runs next only for a signed-in account with one of the roles.
func (a *API) allow(need []string, next staffHandler) http.HandlerFunc {
	return func(w http.ResponseWriter, r *http.Request) {
		if !a.academyReady(w) {
			return
		}
		w.Header().Set("Cache-Control", "no-store")
		me, err := a.session(r)
		switch {
		case err != nil:
			a.fail(w, err)
		case me.Learner == "":
			writeErr(w, http.StatusUnauthorized, "sign in first")
		case !slices.Contains(need, me.Role):
			writeErr(w, http.StatusForbidden, "your account can't open this page")
		default:
			next(w, r, me)
		}
	}
}

func logAdmin(cx context.Context, tx pgx.Tx, actor, action, target, detail string) error {
	_, err := tx.Exec(cx, `INSERT INTO admin_log (actor, action, target, detail) VALUES ($1, $2, $3, $4)`, actor, action, target, detail)
	return err
}

// MakeAdmin gives an existing account the admin role.
func (s *PGStore) MakeAdmin(username string) error {
	username = strings.ToLower(strings.TrimSpace(username))
	cx, cancel := ctx()
	defer cancel()
	return pgx.BeginFunc(cx, s.pool, func(tx pgx.Tx) error {
		tag, err := tx.Exec(cx, `UPDATE accounts SET role = 'admin', suspended_at = NULL WHERE username = $1`, username)
		if err != nil {
			return err
		}
		if tag.RowsAffected() == 0 {
			return fmt.Errorf("there is no account named %q. Create it on the site first (/account)", username)
		}
		return logAdmin(cx, tx, "server", "role", username, RoleAdmin)
	})
}

func pageParam(r *http.Request) int {
	n, _ := strconv.Atoi(r.URL.Query().Get("page"))
	return min(max(n, 1), 10_000)
}

// ---------- Numbers ----------

type adminDay struct {
	Date    string `json:"date"`
	Active  int    `json:"active"`
	Lessons int    `json:"lessons"`
	Solves  int    `json:"solves"`
	Signups int    `json:"signups"`
}

type adminHard struct {
	ID       string `json:"id"`
	Title    string `json:"title"`
	Learners int    `json:"learners"`
	Solved   int    `json:"solved"`
}

func (a *API) adminOverview(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	days, _ := strconv.Atoi(r.URL.Query().Get("days"))
	if !slices.Contains([]int{7, 30, 90}, days) {
		days = 30
	}
	cx, cancel := ctx()
	defer cancel()
	var t struct {
		Learners int `json:"learners"`
		Accounts int `json:"accounts"`
		Active   int `json:"active"` // learners who earned XP in the chosen days
		Lessons  int `json:"lessons"`
		Solves   int `json:"solves"`
		Waiting  int `json:"waiting"` // projects without a review
	}
	// Days begin at midnight where the reader is.
	tz := tzParam(r.URL.Query().Get("tz")).String()
	const from = `((now() AT TIME ZONE $2)::date - $1::int + 1)::timestamp AT TIME ZONE $2`
	err := a.pg.pool.QueryRow(cx, `SELECT (SELECT count(*) FROM learners), (SELECT count(*) FROM accounts),
		(SELECT count(DISTINCT learner_id) FROM xp_events WHERE at >= `+from+`),
		(SELECT count(*) FROM lesson_completions WHERE first_at >= `+from+`),
		(SELECT count(*) FROM practice_progress WHERE solved_at >= `+from+`)`, days, tz).
		Scan(&t.Learners, &t.Accounts, &t.Active, &t.Lessons, &t.Solves)
	if err == nil {
		err = a.pg.pool.QueryRow(cx, latestSubmissions+` SELECT count(*) FROM latest s WHERE `+isProject+` AND s.verdict IS NULL`).Scan(&t.Waiting)
	}
	if err != nil {
		a.fail(w, err)
		return
	}
	rows, err := a.pg.pool.Query(cx, `SELECT to_char(d, 'YYYY-MM-DD'),
			(SELECT count(DISTINCT learner_id)::int FROM xp_events WHERE at >= lo AND at < hi),
			(SELECT count(*)::int FROM lesson_completions WHERE first_at >= lo AND first_at < hi),
			(SELECT count(*)::int FROM practice_progress WHERE solved_at >= lo AND solved_at < hi),
			(SELECT count(*)::int FROM accounts WHERE created_at >= lo AND created_at < hi)
		FROM (SELECT d, d AT TIME ZONE $2 AS lo, (d + interval '1 day') AT TIME ZONE $2 AS hi
			FROM (SELECT ((now() AT TIME ZONE $2)::date - i)::timestamp AS d FROM generate_series(0, $1::int - 1) i) x) y ORDER BY d`, days, tz)
	if err != nil {
		a.fail(w, err)
		return
	}
	byDay, err := pgx.CollectRows(rows, pgx.RowToStructByPos[adminDay])
	if err != nil {
		a.fail(w, err)
		return
	}
	// Where learners get stuck: tried by some, solved by the smallest share.
	rows, err = a.pg.pool.Query(cx, `SELECT challenge_id, '', count(*)::int, count(solved_at)::int FROM practice_progress
		WHERE submits > 0 GROUP BY challenge_id HAVING count(solved_at) < count(*)
		ORDER BY count(solved_at)::real / count(*), count(*) DESC, challenge_id LIMIT 5`)
	if err != nil {
		a.fail(w, err)
		return
	}
	hard, err := pgx.CollectRows(rows, pgx.RowToStructByPos[adminHard])
	if err != nil {
		a.fail(w, err)
		return
	}
	for i := range hard {
		hard[i].Title = a.challengeTitle(hard[i].ID)
	}
	writeJSON(w, http.StatusOK, map[string]any{"days": days, "totals": t, "byDay": byDay, "hard": append([]adminHard{}, hard...)})
}

// ---------- Accounts ----------

type adminUser struct {
	Username   string     `json:"username"`
	Name       string     `json:"name"`
	Role       string     `json:"role"`
	Suspended  bool       `json:"suspended"`
	CreatedAt  time.Time  `json:"createdAt"`
	LastActive *time.Time `json:"lastActive"`
	XP         int        `json:"xp"`
	Lessons    int        `json:"lessons"`
	Solved     int        `json:"solved"`
	Level      int        `json:"level" db:"-"`
}

const selectUsers = `SELECT a.username, l.nickname AS name, a.role, a.suspended_at IS NOT NULL AS suspended, a.created_at,
	(SELECT max(at) FROM xp_events x WHERE x.learner_id = a.learner_id) AS last_active,
	(SELECT coalesce(sum(amount), 0)::int FROM xp_events x WHERE x.learner_id = a.learner_id) AS xp,
	(SELECT count(*)::int FROM lesson_completions c WHERE c.learner_id = a.learner_id) AS lessons,
	(SELECT count(solved_at)::int FROM practice_progress p WHERE p.learner_id = a.learner_id) AS solved
	FROM accounts a JOIN learners l ON l.id = a.learner_id `

func (a *API) users(cx context.Context, where string, args ...any) ([]adminUser, error) {
	rows, err := a.pg.pool.Query(cx, selectUsers+where, args...)
	if err != nil {
		return nil, err
	}
	list, err := pgx.CollectRows(rows, pgx.RowToStructByNameLax[adminUser])
	for i := range list {
		list[i].Level = LevelFor(list[i].XP)
		list[i].Name = displayName(Learner{Nickname: list[i].Name})
	}
	return append([]adminUser{}, list...), err
}

func (a *API) adminUsers(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	q := r.URL.Query()
	find, role, page := strings.TrimSpace(q.Get("q")), q.Get("role"), pageParam(r)
	if len(find) > 200 || role != "" && role != "suspended" && !slices.Contains(roles, role) {
		writeErr(w, http.StatusBadRequest, "check the search and the role")
		return
	}
	cx, cancel := ctx()
	defer cancel()
	// strpos, not LIKE: a % in the search is only a %.
	const where = `WHERE ($1 = '' OR strpos(a.username, lower($1)) > 0 OR strpos(lower(l.nickname), lower($1)) > 0)
		AND ($2 = '' OR a.role = $2 OR $2 = 'suspended' AND a.suspended_at IS NOT NULL)`
	var total int
	if err := a.pg.pool.QueryRow(cx, `SELECT count(*) FROM accounts a JOIN learners l ON l.id = a.learner_id `+where, find, role).Scan(&total); err != nil {
		a.fail(w, err)
		return
	}
	list, err := a.users(cx, where+` ORDER BY a.created_at DESC, a.username LIMIT $3 OFFSET $4`, find, role, adminPage, (page-1)*adminPage)
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"users": list, "total": total, "page": page, "size": adminPage})
}

var errNoUser = errors.New("no such account")

func (a *API) adminPatchUser(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	var body struct {
		Role      *string `json:"role"`
		Suspended *bool   `json:"suspended"`
	}
	if !readJSON(w, r, &body) {
		return
	}
	name := r.PathValue("name")
	switch {
	case body.Role == nil && body.Suspended == nil:
		writeErr(w, http.StatusBadRequest, "nothing to change")
		return
	case body.Role != nil && !slices.Contains(roles, *body.Role):
		writeErr(w, http.StatusBadRequest, "the role must be student, instructor or admin")
		return
	case name == me.Username: // so there is always an admin left
		writeErr(w, http.StatusConflict, "you can't change your own role or suspend yourself")
		return
	}
	cx, cancel := ctx()
	defer cancel()
	err := pgx.BeginFunc(cx, a.pg.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `SELECT pg_advisory_xact_lock($1)`, adminLock); err != nil {
			return err
		}
		// Another admin may have changed my own account since the request began.
		var still bool
		if err := tx.QueryRow(cx, `SELECT role = 'admin' AND suspended_at IS NULL FROM accounts WHERE learner_id = $1`, me.Learner).Scan(&still); err != nil {
			return err
		}
		if !still {
			return errNotAdmin
		}
		var learner, role string
		var suspended bool
		err := tx.QueryRow(cx, `SELECT learner_id, role, suspended_at IS NOT NULL FROM accounts WHERE username = $1 FOR UPDATE`, name).Scan(&learner, &role, &suspended)
		if errors.Is(err, pgx.ErrNoRows) {
			return errNoUser
		}
		if err != nil {
			return err
		}
		if body.Role != nil && *body.Role != role {
			if _, err := tx.Exec(cx, `UPDATE accounts SET role = $2 WHERE learner_id = $1`, learner, *body.Role); err != nil {
				return err
			}
			if err := logAdmin(cx, tx, me.Username, "role", name, *body.Role); err != nil {
				return err
			}
		}
		if body.Suspended != nil && *body.Suspended != suspended {
			action := "restore"
			if *body.Suspended {
				action = "suspend"
				if _, err := tx.Exec(cx, `DELETE FROM sessions WHERE learner_id = $1`, learner); err != nil {
					return err
				}
			}
			if _, err := tx.Exec(cx, `UPDATE accounts SET suspended_at = CASE WHEN $2 THEN now() END WHERE learner_id = $1`, learner, *body.Suspended); err != nil {
				return err
			}
			return logAdmin(cx, tx, me.Username, action, name, "")
		}
		return nil
	})
	switch {
	case errors.Is(err, errNoUser):
		writeErr(w, http.StatusNotFound, err.Error())
		return
	case errors.Is(err, errNotAdmin):
		writeErr(w, http.StatusForbidden, err.Error())
		return
	case err != nil:
		a.fail(w, err)
		return
	}
	list, err := a.users(cx, `WHERE a.username = $1`, name)
	if err != nil || len(list) == 0 {
		a.fail(w, fmt.Errorf("read %s back: %v", name, err))
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"user": list[0]})
}

var errNotAdmin = errors.New("your account can't open this page")

// ---------- Submissions ----------

// The newest submission of each learner to each challenge, with its review.
const latestSubmissions = `WITH latest AS (SELECT s.*, v.verdict, v.feedback, v.reviewer, v.at AS reviewed_at FROM (
	SELECT DISTINCT ON (learner_id, challenge_id) id, learner_id, challenge_id, ok, passed, total, at
	FROM practice_submissions WHERE mode = 'submit' ORDER BY learner_id, challenge_id, at DESC, id DESC
	) s LEFT JOIN submission_reviews v ON v.submission_id = s.id)`

const isProject = `(s.challenge_id LIKE 'pj-%' OR s.challenge_id LIKE 'py-m%-project')`

type Review struct {
	Verdict  string    `json:"verdict"` // "good" or "changes"
	Feedback string    `json:"feedback"`
	Reviewer string    `json:"reviewer,omitempty"` // for staff only
	At       time.Time `json:"at"`
}

type adminSubmissionRow struct {
	ID          int64     `json:"id"`
	ChallengeID string    `json:"challengeId"`
	Title       string    `json:"title"`
	Learner     string    `json:"learner"` // display name
	Username    string    `json:"username,omitempty"`
	OK          bool      `json:"ok"`
	Passed      int       `json:"passed"`
	Total       int       `json:"total"`
	At          time.Time `json:"at"`
	Review      *Review   `json:"review"`
}

const submissionColumns = `s.id, s.challenge_id, l.nickname, coalesce(a.username, ''), s.ok, s.passed, s.total, s.at, s.verdict, s.feedback, s.reviewer, s.reviewed_at`

func (a *API) scanSubmission(row pgx.CollectableRow) (adminSubmissionRow, error) {
	var s adminSubmissionRow
	var verdict, feedback, reviewer *string
	var at *time.Time
	err := row.Scan(&s.ID, &s.ChallengeID, &s.Learner, &s.Username, &s.OK, &s.Passed, &s.Total, &s.At, &verdict, &feedback, &reviewer, &at)
	if verdict != nil {
		s.Review = &Review{*verdict, *feedback, *reviewer, *at}
	}
	s.Title, s.Learner = a.challengeTitle(s.ChallengeID), displayName(Learner{Nickname: s.Learner})
	return s, err
}

// findChallenge looks in Practice Missions, the projects and the Python course.
func (a *API) findChallenge(id string) *PracticeChallenge {
	if a.practice != nil {
		if c := a.practice.byID[id]; c != nil {
			return c
		}
	}
	if c := a.projects[id]; c != nil {
		return c
	}
	if a.py != nil {
		return a.py.Tasks[id]
	}
	return nil
}

func (a *API) challengeTitle(id string) string {
	if c := a.findChallenge(id); c != nil {
		return c.Title
	}
	return id
}

func (a *API) adminSubmissions(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	q := r.URL.Query()
	where := []string{}
	switch q.Get("kind") {
	case "", "projects":
		where = append(where, isProject)
	case "exercises":
		where = append(where, "NOT "+isProject)
	case "all":
	default:
		writeErr(w, http.StatusBadRequest, "unknown kind")
		return
	}
	switch q.Get("status") {
	case "", "waiting":
		where = append(where, "s.verdict IS NULL")
	case "reviewed":
		where = append(where, "s.verdict IS NOT NULL")
	case "all":
	default:
		writeErr(w, http.StatusBadRequest, "unknown status")
		return
	}
	filter := ""
	if len(where) > 0 {
		filter = " WHERE " + strings.Join(where, " AND ")
	}
	page := pageParam(r)
	cx, cancel := ctx()
	defer cancel()
	var total int
	if err := a.pg.pool.QueryRow(cx, latestSubmissions+` SELECT count(*) FROM latest s`+filter).Scan(&total); err != nil {
		a.fail(w, err)
		return
	}
	rows, err := a.pg.pool.Query(cx, latestSubmissions+` SELECT `+submissionColumns+` FROM latest s
		JOIN learners l ON l.id = s.learner_id LEFT JOIN accounts a ON a.learner_id = s.learner_id`+filter+` ORDER BY s.at DESC, s.id DESC LIMIT $1 OFFSET $2`, adminPage, (page-1)*adminPage)
	if err != nil {
		a.fail(w, err)
		return
	}
	list, err := pgx.CollectRows(rows, a.scanSubmission)
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"submissions": append([]adminSubmissionRow{}, list...), "total": total, "page": page, "size": adminPage})
}

func submissionID(w http.ResponseWriter, r *http.Request) (int64, bool) {
	id, err := strconv.ParseInt(r.PathValue("id"), 10, 64)
	if err != nil || id < 1 {
		writeErr(w, http.StatusNotFound, "no such submission")
		return 0, false
	}
	return id, true
}

func (a *API) adminSubmission(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	id, ok := submissionID(w, r)
	if !ok {
		return
	}
	cx, cancel := ctx()
	defer cancel()
	rows, err := a.pg.pool.Query(cx, `SELECT `+submissionColumns+` FROM (SELECT p.*, v.verdict, v.feedback, v.reviewer, v.at AS reviewed_at
			FROM practice_submissions p LEFT JOIN submission_reviews v ON v.submission_id = p.id WHERE p.id = $1 AND p.mode = 'submit') s
		JOIN learners l ON l.id = s.learner_id LEFT JOIN accounts a ON a.learner_id = s.learner_id`, id)
	if err != nil {
		a.fail(w, err)
		return
	}
	s, err := pgx.CollectExactlyOneRow(rows, a.scanSubmission)
	if errors.Is(err, pgx.ErrNoRows) {
		writeErr(w, http.StatusNotFound, "no such submission")
		return
	}
	var code, runErr string
	var raw []byte
	if err == nil {
		err = a.pg.pool.QueryRow(cx, `SELECT code, error, results FROM practice_submissions WHERE id = $1`, id).Scan(&code, &runErr, &raw)
	}
	if err != nil {
		a.fail(w, err)
		return
	}
	results := []TestResult{}
	_ = json.Unmarshal(raw, &results)
	task := map[string]any{"description": "", "requirements": []string{}}
	if c := a.findChallenge(s.ChallengeID); c != nil {
		task["description"], task["requirements"] = c.Description, append([]string{}, c.Requirements...)
	}
	writeJSON(w, http.StatusOK, map[string]any{"submission": s, "code": code, "error": runErr, "results": results, "task": task})
}

func (a *API) adminReview(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	id, ok := submissionID(w, r)
	if !ok {
		return
	}
	var body struct {
		Verdict  string `json:"verdict"`
		Feedback string `json:"feedback"`
	}
	if !readJSONLimit(w, r, &body, 16<<10) { // Myanmar text needs 3 bytes a letter
		return
	}
	body.Feedback = strings.TrimSpace(body.Feedback)
	switch {
	case body.Verdict != "good" && body.Verdict != "changes":
		writeErr(w, http.StatusBadRequest, "choose a result")
		return
	case body.Verdict == "changes" && body.Feedback == "":
		writeErr(w, http.StatusBadRequest, "say what to change")
		return
	case utf8.RuneCountInString(body.Feedback) > maxFeedback:
		writeErr(w, http.StatusBadRequest, fmt.Sprintf("keep the feedback under %d characters", maxFeedback))
		return
	}
	cx, cancel := ctx()
	defer cancel()
	v := Review{Verdict: body.Verdict, Feedback: body.Feedback, Reviewer: me.Username}
	err := a.pg.pool.QueryRow(cx, `INSERT INTO submission_reviews (submission_id, reviewer, verdict, feedback)
		SELECT id, $2, $3, $4 FROM practice_submissions WHERE id = $1 AND mode = 'submit'
		ON CONFLICT (submission_id) DO UPDATE SET reviewer = $2, verdict = $3, feedback = $4, at = now() RETURNING at`, id, me.Username, body.Verdict, body.Feedback).Scan(&v.At)
	if errors.Is(err, pgx.ErrNoRows) {
		writeErr(w, http.StatusNotFound, "no such submission")
		return
	}
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"review": v})
}

// ---------- Announcements ----------

type Announcement struct {
	ID        int64      `json:"id"`
	Title     string     `json:"title"`
	Text      string     `json:"text"`
	Author    string     `json:"author"`
	CreatedAt time.Time  `json:"createdAt"`
	Until     *time.Time `json:"until"`
}

func (s *PGStore) announcements(cx context.Context, all bool) ([]Announcement, error) {
	rows, err := s.pool.Query(cx, `SELECT id, title, body, author, created_at, until FROM announcements
		WHERE $1 OR until IS NULL OR until > now() ORDER BY created_at DESC, id DESC LIMIT 50`, all)
	if err != nil {
		return nil, err
	}
	list, err := pgx.CollectRows(rows, pgx.RowToStructByPos[Announcement])
	return append([]Announcement{}, list...), err
}

func (a *API) adminAnnouncements(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	cx, cancel := ctx()
	defer cancel()
	list, err := a.pg.announcements(cx, true)
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"announcements": list})
}

func (a *API) adminAnnounce(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	var body struct {
		Title string `json:"title"`
		Text  string `json:"text"`
		Days  int    `json:"days"` // 0: until it is removed
	}
	if !readJSONLimit(w, r, &body, 16<<10) {
		return
	}
	body.Title, body.Text = strings.TrimSpace(body.Title), strings.TrimSpace(body.Text)
	switch {
	case body.Title == "" || body.Text == "":
		writeErr(w, http.StatusBadRequest, "write a title and a message")
		return
	case utf8.RuneCountInString(body.Title) > 80 || utf8.RuneCountInString(body.Text) > 500:
		writeErr(w, http.StatusBadRequest, "keep the title under 80 characters and the message under 500")
		return
	case body.Days < 0 || body.Days > 365:
		writeErr(w, http.StatusBadRequest, "choose between 1 and 365 days")
		return
	}
	var until *time.Time
	if body.Days > 0 {
		t := time.Now().AddDate(0, 0, body.Days)
		until = &t
	}
	cx, cancel := ctx()
	defer cancel()
	n := Announcement{Title: body.Title, Text: body.Text, Author: me.Username, Until: until}
	err := pgx.BeginFunc(cx, a.pg.pool, func(tx pgx.Tx) error {
		if err := tx.QueryRow(cx, `INSERT INTO announcements (title, body, author, until) VALUES ($1, $2, $3, $4) RETURNING id, created_at`,
			n.Title, n.Text, n.Author, until).Scan(&n.ID, &n.CreatedAt); err != nil {
			return err
		}
		return logAdmin(cx, tx, me.Username, "announce", n.Title, "")
	})
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusCreated, map[string]any{"announcement": n})
}

func (a *API) adminUnannounce(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	id, _ := strconv.ParseInt(r.PathValue("id"), 10, 64)
	cx, cancel := ctx()
	defer cancel()
	err := pgx.BeginFunc(cx, a.pg.pool, func(tx pgx.Tx) error {
		var title string
		if err := tx.QueryRow(cx, `DELETE FROM announcements WHERE id = $1 RETURNING title`, id).Scan(&title); err != nil {
			return err
		}
		return logAdmin(cx, tx, me.Username, "unannounce", title, "")
	})
	if errors.Is(err, pgx.ErrNoRows) {
		writeErr(w, http.StatusNotFound, "no such announcement")
		return
	}
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]bool{"ok": true})
}

// ---------- The log ----------

type adminLogRow struct {
	ID     int64     `json:"id"`
	Actor  string    `json:"actor"`
	Action string    `json:"action"`
	Target string    `json:"target"`
	Detail string    `json:"detail"`
	At     time.Time `json:"at"`
}

func (a *API) adminLog(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	cx, cancel := ctx()
	defer cancel()
	rows, err := a.pg.pool.Query(cx, `SELECT id, actor, action, target, detail, at FROM admin_log ORDER BY id DESC LIMIT 100`)
	if err != nil {
		a.fail(w, err)
		return
	}
	list, err := pgx.CollectRows(rows, pgx.RowToStructByPos[adminLogRow])
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"log": append([]adminLogRow{}, list...)})
}
