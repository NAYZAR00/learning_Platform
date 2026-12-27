package main

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"net/http"
	"regexp"
	"slices"
	"strconv"
	"strings"
	"time"
	"unicode/utf8"

	"github.com/jackc/pgx/v5"
)

// The pages where content is edited. Instructors write drafts and check them;
// admins also publish, hide and restore.

const (
	contentPage  = 30
	maxContent   = 512 << 10
	contentLock  = 7302
	maxVersions  = 20
	maxTextCount = 400
)

func (a *API) contentRoutes(mux *http.ServeMux) {
	staff, admin := []string{RoleInstructor, RoleAdmin}, []string{RoleAdmin}
	mux.HandleFunc("GET /api/translations", a.getTranslations)
	mux.HandleFunc("PUT /api/admin/translations", a.allow(admin, a.putTranslations))
	mux.HandleFunc("GET /api/admin/content", a.allow(staff, a.contentChoices))
	mux.HandleFunc("GET /api/admin/content/{kind}", a.allow(staff, a.contentList))
	mux.HandleFunc("GET /api/admin/content/{kind}/{ref}", a.allow(staff, a.contentGet))
	mux.HandleFunc("GET /api/admin/content/{kind}/{ref}/versions/{vid}", a.allow(staff, a.contentVersion))
	mux.HandleFunc("PUT /api/admin/content/{kind}/{ref}", a.allow(staff, a.contentSave))
	mux.HandleFunc("POST /api/admin/content/{kind}/{ref}/check", a.allow(staff, a.contentCheck))
	mux.HandleFunc("POST /api/admin/content/{kind}/{ref}/state", a.allow(staff, a.contentState))
}

// contentEdits is what counts now for every edited item.
func contentEdits(cx context.Context, q querier) ([]contentEdit, error) {
	rows, err := q.Query(cx, `SELECT kind, ref, state, data FROM (
		SELECT DISTINCT ON (kind, ref) id, kind, ref, state, data FROM content_versions WHERE state <> 'draft' ORDER BY kind, ref, id DESC) v
		ORDER BY (SELECT min(id) FROM content_versions f WHERE f.kind = v.kind AND f.ref = v.ref)`)
	if err != nil {
		return nil, err
	}
	return pgx.CollectRows(rows, pgx.RowToStructByPos[contentEdit])
}

func (a *API) contentKind(w http.ResponseWriter, r *http.Request) (string, bool) {
	kind := r.PathValue("kind")
	if !slices.Contains(contentKinds, kind) {
		writeErr(w, http.StatusNotFound, "no such kind of content")
		return "", false
	}
	if a.site == nil || !a.contentReady() {
		writeErr(w, http.StatusServiceUnavailable, "content can't be edited on this server")
		return "", false
	}
	return kind, true
}

type choice struct {
	ID    string `json:"id"`
	Title string `json:"title"`
	Group string `json:"group,omitempty"`
}

// contentChoices fills the drop-down lists of the forms.
func (a *API) contentChoices(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	if a.site == nil || !a.contentReady() {
		writeErr(w, http.StatusServiceUnavailable, "content can't be edited on this server")
		return
	}
	c := a.site.now.Load().content
	topics, kinds, courses, units, steps, metrics := []choice{}, []choice{}, []choice{}, []choice{}, []choice{}, []choice{}
	for _, x := range c.Practice.Categories {
		topics = append(topics, choice{ID: x.ID, Title: x.Title})
	}
	for id, t := range practiceKinds {
		kinds = append(kinds, choice{ID: id, Title: t})
	}
	for _, s := range c.allCourses() {
		if s.ID != "projects" {
			courses = append(courses, choice{ID: s.ID, Title: s.Title})
		}
	}
	for _, u := range c.allUnits() {
		units = append(units, choice{ID: u.ID, Title: fmt.Sprintf("%d. %s", u.Number, u.Title)})
		for _, l := range u.Lessons {
			if l.Kind != "checkpoint" {
				steps = append(steps, choice{l.ID, l.Title, u.ID})
			}
		}
	}
	for id, m := range badgeMetrics {
		metrics = append(metrics, choice{ID: id, Title: m.Label})
	}
	byTitle := func(a, b choice) int { return strings.Compare(a.Title, b.Title) }
	slices.SortFunc(kinds, byTitle)
	slices.SortFunc(metrics, byTitle)
	writeJSON(w, http.StatusOK, map[string]any{"topics": topics, "kinds": kinds, "courses": courses, "units": units, "steps": steps, "metrics": metrics, "runner": a.runner != nil})
}

func (c *Content) allUnits() []Unit {
	if c.units != nil {
		return c.units
	}
	return c.Course.Units
}

func (c *Content) allCourses() []PathStage {
	if c.stage != nil {
		return c.stage
	}
	return c.Course.Stages
}

type contentRow struct {
	ID    string     `json:"id"`
	Title string     `json:"title"`
	Group string     `json:"group"`
	State string     `json:"state"` // original, edited, new, hidden or draft (never published)
	Draft bool       `json:"draft"` // there is a newer draft
	By    string     `json:"by,omitempty"`
	At    *time.Time `json:"at,omitempty"`
}

func (c *Content) rows(kind string) []contentRow {
	out := []contentRow{}
	add := func(id, title, group string) {
		out = append(out, contentRow{ID: id, Title: title, Group: group, State: "original"})
	}
	switch kind {
	case kindChallenge:
		for _, cat := range c.Practice.Categories {
			for _, x := range c.Practice.Challenges {
				if x.Category == cat.ID {
					add(x.ID, x.Title, cat.Title)
				}
			}
		}
	case kindProject:
		ps := make([]*PracticeChallenge, 0, len(c.Projects))
		for _, x := range c.Projects {
			ps = append(ps, x)
		}
		slices.SortFunc(ps, func(a, b *PracticeChallenge) int { return a.Position - b.Position })
		for _, x := range ps {
			add(x.ID, x.Title, "")
		}
	case kindCourse:
		for _, s := range c.allCourses() {
			if s.ID != "projects" {
				add(s.ID, s.Title, "")
			}
		}
	case kindUnit:
		for _, s := range c.allCourses() {
			for _, u := range c.allUnits() {
				if slices.Contains(s.Units, u.ID) {
					add(u.ID, fmt.Sprintf("%d. %s", u.Number, u.Title), s.Title)
				}
			}
		}
	case kindLesson:
		for _, u := range c.allUnits() {
			for _, l := range u.Lessons {
				if l.Kind != "checkpoint" && c.Course.Content[l.ID] != nil {
					add(l.ID, l.Title, fmt.Sprintf("%d. %s", u.Number, u.Title))
				}
			}
		}
	case kindPyLesson, kindPyTask:
		for _, m := range c.Py.Modules {
			group := fmt.Sprintf("%d. %s", m.Number, m.Title)
			for _, l := range c.Py.moduleLessons(m.ID) {
				if kind == kindPyLesson {
					add(l.ID, fmt.Sprintf("%d.%d %s", m.Number, l.Number, l.Title), group)
					continue
				}
				for _, id := range append(slices.Clone(l.TaskIDs), l.ChallengeID) {
					if t := c.Py.Tasks[id]; t != nil {
						add(id, t.Title, fmt.Sprintf("%d.%d %s", m.Number, l.Number, l.Title))
					}
				}
			}
			if kind == kindPyTask {
				for _, id := range append(slices.Clone(c.Py.Tests[m.ID]), c.Py.Projects[m.ID]) {
					if t := c.Py.Tasks[id]; t != nil {
						add(id, t.Title, group)
					}
				}
			}
		}
	case kindBadge:
		for _, b := range c.Course.badges() {
			if !b.hidden {
				add(b.ID, b.Title, "")
			}
		}
	}
	return out
}

func (a *API) contentList(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	kind, ok := a.contentKind(w, r)
	if !ok {
		return
	}
	q, page := strings.ToLower(strings.TrimSpace(r.URL.Query().Get("q"))), pageParam(r)
	group, only := r.URL.Query().Get("group"), r.URL.Query().Get("state")
	content := a.site.now.Load().content
	rows := content.rows(kind)
	at := map[string]int{}
	for i, x := range rows {
		at[x.ID] = i
	}
	cx, cancel := ctx()
	defer cancel()
	res, err := a.pg.pool.Query(cx, `SELECT DISTINCT ON (ref, state = 'draft') ref, state, author, at,
		coalesce(data, (SELECT data FROM content_versions d WHERE d.kind = v.kind AND d.ref = v.ref AND d.data IS NOT NULL ORDER BY d.id DESC LIMIT 1))->>'title'
		FROM content_versions v WHERE kind = $1 ORDER BY ref, state = 'draft', id DESC`, kind)
	if err != nil {
		a.fail(w, err)
		return
	}
	var ref, state, author string
	var title *string
	var when time.Time
	if _, err := pgx.ForEachRow(res, []any{&ref, &state, &author, &when, &title}, func() error {
		i, live := at[ref]
		if !live {
			row := contentRow{ID: ref, State: state, Group: "Not on the site"}
			if title != nil {
				row.Title = *title
			}
			i = len(rows)
			rows, at[ref] = append(rows, row), i
		}
		x := &rows[i]
		t := when
		x.By, x.At = author, &t
		switch state {
		case "draft":
			x.Draft = true
		case "live":
			x.State = "edited"
			if !live {
				x.State = "hidden" // it no longer fits, so it was left out
			} else if a.site.first.doc(kind, ref) == nil {
				x.State = "new"
			}
		case "hidden":
			if x.State = "hidden"; x.Title == "" { // hidden without ever being edited
				for _, b := range a.site.base.rows(kind) {
					if b.ID == ref {
						x.Title = b.Title
					}
				}
			}
		}
		return nil
	}); err != nil {
		a.fail(w, err)
		return
	}
	groups := []string{}
	for _, x := range rows {
		if x.Group != "" && !slices.Contains(groups, x.Group) {
			groups = append(groups, x.Group)
		}
	}
	rows = slices.DeleteFunc(rows, func(x contentRow) bool {
		return q != "" && !strings.Contains(strings.ToLower(x.Title), q) && !strings.Contains(strings.ToLower(x.ID), q) || group != "" && x.Group != group ||
			only == "draft" && !x.Draft || only == "changed" && (x.State == "original" && !x.Draft) || only == "hidden" && x.State != "hidden"
	})
	total := len(rows)
	from := min((page-1)*contentPage, total)
	writeJSON(w, http.StatusOK, map[string]any{"items": rows[from:min(from+contentPage, total)], "total": total, "page": page, "size": contentPage, "groups": groups})
}

type contentVersionRow struct {
	ID     int64     `json:"id"`
	State  string    `json:"state"`
	Author string    `json:"author"`
	At     time.Time `json:"at"`
	Has    bool      `json:"has"` // it can be opened
}

func (a *API) contentGet(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	kind, ok := a.contentKind(w, r)
	if !ok {
		return
	}
	a.contentAnswer(w, http.StatusOK, kind, r.PathValue("ref"), nil)
}

// contentAnswer is an item with its newest text, its state and its history.
func (a *API) contentAnswer(w http.ResponseWriter, status int, kind, ref string, extra map[string]any) {
	cx, cancel := ctx()
	defer cancel()
	rows, err := a.pg.pool.Query(cx, `SELECT id, state, author, at, data IS NOT NULL FROM content_versions WHERE kind = $1 AND ref = $2 ORDER BY id DESC LIMIT $3`, kind, ref, maxVersions)
	if err != nil {
		a.fail(w, err)
		return
	}
	versions, err := pgx.CollectRows(rows, pgx.RowToStructByPos[contentVersionRow])
	if err != nil {
		a.fail(w, err)
		return
	}
	out := map[string]any{"kind": kind, "id": ref, "versions": append([]contentVersionRow{}, versions...), "base": int64(0), "draft": false, "state": "original"}
	original := a.site.first.doc(kind, ref)
	out["hasOriginal"] = original != nil
	doc := original
	if len(versions) > 0 {
		out["base"], out["draft"] = versions[0].ID, versions[0].State == "draft"
		var data json.RawMessage
		var state *string
		err := a.pg.pool.QueryRow(cx, `SELECT
			(SELECT state FROM content_versions WHERE kind = $1 AND ref = $2 AND state <> 'draft' ORDER BY id DESC LIMIT 1),
			(SELECT data FROM content_versions WHERE kind = $1 AND ref = $2 AND ($3 OR data IS NOT NULL) ORDER BY id DESC LIMIT 1)`, kind, ref, versions[0].State == "original").Scan(&state, &data)
		if err != nil {
			a.fail(w, err)
			return
		}
		switch {
		case state == nil && original == nil:
			out["state"] = "draft"
		case state == nil:
		case *state == "live" && original == nil:
			out["state"] = "new"
		case *state == "live":
			out["state"] = "edited"
		default:
			out["state"] = *state
		}
		if data != nil {
			doc = data
		}
	}
	if doc == nil {
		writeErr(w, http.StatusNotFound, errGone.Error())
		return
	}
	out["doc"] = doc
	for k, v := range extra {
		out[k] = v
	}
	writeJSON(w, status, out)
}

func (a *API) contentVersion(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	kind, ok := a.contentKind(w, r)
	if !ok {
		return
	}
	ref := r.PathValue("ref")
	if r.PathValue("vid") == "original" {
		if d := a.site.first.doc(kind, ref); d != nil {
			writeJSON(w, http.StatusOK, map[string]any{"doc": d})
			return
		}
	}
	vid, _ := strconv.ParseInt(r.PathValue("vid"), 10, 64)
	cx, cancel := ctx()
	defer cancel()
	var data json.RawMessage
	err := a.pg.pool.QueryRow(cx, `SELECT data FROM content_versions WHERE id = $1 AND kind = $2 AND ref = $3 AND data IS NOT NULL`, vid, kind, ref).Scan(&data)
	if errors.Is(err, pgx.ErrNoRows) {
		writeErr(w, http.StatusNotFound, "no such version")
		return
	}
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"doc": data})
}

type contentBody struct {
	Doc     json.RawMessage `json:"doc"`
	Publish bool            `json:"publish"`
	Base    int64           `json:"base"` // the newest version the editor has seen
}

// liveDoc is what learners have now, to see which code is new.
func (a *API) liveDoc(cx context.Context, kind, ref string) (any, error) {
	var data json.RawMessage
	var state string
	err := a.pg.pool.QueryRow(cx, `SELECT state, data FROM content_versions WHERE kind = $1 AND ref = $2 AND state <> 'draft' ORDER BY id DESC LIMIT 1`, kind, ref).Scan(&state, &data)
	if err != nil && !errors.Is(err, pgx.ErrNoRows) {
		return nil, err
	}
	if state == "live" {
		return data, nil
	}
	return a.site.first.doc(kind, ref), nil
}

func (a *API) contentCheck(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	kind, ok := a.contentKind(w, r)
	if !ok {
		return
	}
	var body contentBody
	if !readJSONLimit(w, r, &body, maxContent) {
		return
	}
	ref := r.PathValue("ref")
	cx, cancel := context.WithTimeout(r.Context(), 2*time.Minute)
	defer cancel()
	if ref == "new" { // any free name does for a check
		var err error
		if ref, err = a.newRef(cx, a.pg.pool, kind, body.Doc); err != nil {
			a.contentRefused(w, err)
			return
		}
	}
	edits, err := contentEdits(cx, a.pg.pool)
	if err != nil {
		a.fail(w, err)
		return
	}
	if _, err := a.withEdit(edits, contentEdit{kind, ref, "live", body.Doc}); err != nil {
		a.contentRefused(w, err)
		return
	}
	problems := []contentProblem{}
	if hasCode(kind) {
		old, err := a.liveDoc(cx, kind, ref)
		if err != nil {
			a.fail(w, err)
			return
		}
		if problems, err = a.checkContent(cx, kind, body.Doc, old); err != nil {
			a.contentRefused(w, err)
			return
		}
	}
	writeJSON(w, http.StatusOK, map[string]any{"problems": problems})
}

func (a *API) withEdit(edits []contentEdit, e contentEdit) (Content, error) {
	i := slices.IndexFunc(edits, func(x contentEdit) bool { return x.Kind == e.Kind && x.Ref == e.Ref })
	_, before, _ := a.site.base.with(edits, &contentEdit{})
	edits = slices.Clone(edits)
	if i < 0 {
		edits = append(edits, e)
	} else {
		edits[i] = e
	}
	c, left, err := a.site.base.with(edits, &e)
	if err != nil {
		return c, err
	}
	for _, x := range left {
		if x.State == "live" && !slices.ContainsFunc(before, func(b contentEdit) bool { return b.Kind == x.Kind && b.Ref == x.Ref }) && (x.Kind != e.Kind || x.Ref != e.Ref) {
			var d struct {
				Title string `json:"title"`
			}
			_ = json.Unmarshal(x.Data, &d)
			return c, fmt.Errorf("that would take %q off the site too. Move or hide it first", d.Title)
		}
	}
	return c, nil
}

var (
	errStale   = errors.New("someone else changed this while you were writing. Copy what you need, then load the page again")
	errStorage = errors.New("storage")
)

func (a *API) contentRefused(w http.ResponseWriter, err error) {
	switch {
	case errors.Is(err, errStorage):
		a.fail(w, err)
	case errors.Is(err, errStale):
		writeErr(w, http.StatusConflict, err.Error())
	case errors.Is(err, errGone):
		writeErr(w, http.StatusNotFound, err.Error())
	case runnerDown(err):
		writeErr(w, http.StatusServiceUnavailable, "the sandbox can't run code right now, so this can't be checked. Save a draft and try again later")
	default:
		writeErr(w, http.StatusUnprocessableEntity, err.Error())
	}
}

func (a *API) contentSave(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	kind, ok := a.contentKind(w, r)
	if !ok {
		return
	}
	var body contentBody
	if !readJSONLimit(w, r, &body, maxContent) {
		return
	}
	var fields map[string]json.RawMessage
	if json.Unmarshal(body.Doc, &fields) != nil || fields == nil {
		writeErr(w, http.StatusBadRequest, "invalid JSON body")
		return
	}
	if body.Publish && me.Role != RoleAdmin {
		writeErr(w, http.StatusForbidden, "only an admin can publish. Save it as a draft")
		return
	}
	ref, status := r.PathValue("ref"), http.StatusOK
	cx, cancel := context.WithTimeout(r.Context(), 2*time.Minute)
	defer cancel()
	problems := []contentProblem{}
	if body.Publish {
		// The slow part, before anything is locked.
		var old any
		if ref != "new" {
			var err error
			if old, err = a.liveDoc(cx, kind, ref); err != nil {
				a.fail(w, err)
				return
			}
		}
		if hasCode(kind) {
			// Its form first: the check trusts it.
			edits, err := contentEdits(cx, a.pg.pool)
			if err != nil {
				a.fail(w, err)
				return
			}
			name := ref
			if name == "new" {
				if name, err = a.newRef(cx, a.pg.pool, kind, body.Doc); err != nil {
					a.contentRefused(w, err)
					return
				}
			}
			if _, err := a.withEdit(edits, contentEdit{kind, name, "live", body.Doc}); err != nil {
				a.contentRefused(w, err)
				return
			}
			if problems, err = a.checkContent(cx, kind, body.Doc, old); err != nil {
				a.contentRefused(w, err)
				return
			}
			if slices.ContainsFunc(problems, func(p contentProblem) bool { return !p.Note }) {
				writeJSON(w, http.StatusUnprocessableEntity, map[string]any{"error": "it can't go live yet", "problems": problems})
				return
			}
		}
	}
	state := "draft"
	if body.Publish {
		state = "live"
	}
	if ref == "new" {
		status = http.StatusCreated
	}
	ref, err := a.saveContent(cx, kind, ref, state, body.Doc, body.Base, me.Username)
	if err != nil {
		a.contentRefused(w, err)
		return
	}
	a.contentAnswer(w, status, kind, ref, map[string]any{"problems": problems})
}

// saveContent stores a version and, unless it is a draft, puts it on the site.
func (a *API) saveContent(cx context.Context, kind, ref, state string, data json.RawMessage, base int64, author string) (string, error) {
	a.site.mu.Lock()
	defer a.site.mu.Unlock()
	var next *Content
	storage := func(err error) error { return fmt.Errorf("%w: %v", errStorage, err) }
	err := pgx.BeginFunc(cx, a.pg.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `SELECT pg_advisory_xact_lock($1)`, contentLock); err != nil {
			return storage(err)
		}
		if ref == "new" {
			var err error
			if ref, err = a.newRef(cx, tx, kind, data); err != nil {
				return err
			}
		} else {
			var latest int64
			if err := tx.QueryRow(cx, `SELECT coalesce(max(id), 0) FROM content_versions WHERE kind = $1 AND ref = $2`, kind, ref).Scan(&latest); err != nil {
				return storage(err)
			}
			if latest != base {
				return errStale
			}
			if latest == 0 && a.site.first.doc(kind, ref) == nil {
				return errGone
			}
		}
		title, keepDraft := ref, state == "hidden" || state == "shown"
		if state == "shown" { // back to the last text that was live
			state = "original"
			err := tx.QueryRow(cx, `SELECT data FROM content_versions WHERE kind = $1 AND ref = $2 AND state = 'live' ORDER BY id DESC LIMIT 1`, kind, ref).Scan(&data)
			if err == nil {
				state = "live"
			} else if !errors.Is(err, pgx.ErrNoRows) {
				return storage(err)
			}
		}
		if state == "hidden" {
			err := tx.QueryRow(cx, `SELECT data FROM content_versions WHERE kind = $1 AND ref = $2 AND state = 'live' ORDER BY id DESC LIMIT 1`, kind, ref).Scan(&data)
			if err != nil && !errors.Is(err, pgx.ErrNoRows) {
				return storage(err)
			}
		}
		if state == "original" && a.site.first.doc(kind, ref) == nil {
			return errors.New("this has no built-in version")
		}
		if !keepDraft {
			if _, err := tx.Exec(cx, `DELETE FROM content_versions WHERE kind = $1 AND ref = $2 AND state = 'draft'`, kind, ref); err != nil {
				return storage(err)
			}
		}
		if state == "discard" {
			return nil
		}
		if state != "draft" {
			edits, err := contentEdits(cx, tx)
			if err != nil {
				return storage(err)
			}
			c, err := a.withEdit(edits, contentEdit{kind, ref, state, data})
			if err != nil {
				return err
			}
			next = &c
		}
		if _, err := tx.Exec(cx, `INSERT INTO content_versions (kind, ref, state, data, author) VALUES ($1, $2, $3, $4, $5)`, kind, ref, state, data, author); err != nil {
			return storage(err)
		}
		if keepDraft { // a draft is always the newest row
			if _, err := tx.Exec(cx, `UPDATE content_versions SET id = nextval('content_versions_id_seq') WHERE kind = $1 AND ref = $2 AND state = 'draft'`, kind, ref); err != nil {
				return storage(err)
			}
		}
		if state != "draft" {
			if data == nil {
				data, _ = json.Marshal(a.site.first.doc(kind, ref))
			}
			var d struct {
				Title string `json:"title"`
			}
			if json.Unmarshal(data, &d) == nil && d.Title != "" {
				title = d.Title
			}
			if err := logAdmin(cx, tx, author, "content-"+state, title, kind); err != nil {
				return storage(err)
			}
		}
		return nil
	})
	if err == nil && next != nil {
		a.site.swap(*next)
	}
	return ref, err
}

func (a *API) contentState(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	kind, ok := a.contentKind(w, r)
	if !ok {
		return
	}
	var body struct {
		State string `json:"state"`
		Base  int64  `json:"base"`
	}
	if !readJSON(w, r, &body) {
		return
	}
	if !slices.Contains([]string{"hidden", "shown", "original", "discard"}, body.State) {
		writeErr(w, http.StatusBadRequest, "unknown state")
		return
	}
	if body.State != "discard" && me.Role != RoleAdmin {
		writeErr(w, http.StatusForbidden, "only an admin can change what learners see")
		return
	}
	ref := r.PathValue("ref")
	if ref == "new" {
		writeErr(w, http.StatusNotFound, errGone.Error())
		return
	}
	if _, err := a.saveContent(r.Context(), kind, ref, body.State, nil, body.Base, me.Username); err != nil {
		a.contentRefused(w, err)
		return
	}
	if body.State == "discard" { // a new item is gone with its draft
		var n int
		if err := a.pg.pool.QueryRow(r.Context(), `SELECT count(*) FROM content_versions WHERE kind = $1 AND ref = $2`, kind, ref).Scan(&n); err != nil {
			a.fail(w, err)
			return
		}
		if n == 0 && a.site.first.doc(kind, ref) == nil {
			writeJSON(w, http.StatusOK, map[string]any{"gone": true})
			return
		}
	}
	a.contentAnswer(w, http.StatusOK, kind, ref, nil)
}

var notSlug = regexp.MustCompile(`[^a-z0-9]+`)

// newRef picks the id of a new item. It never changes afterwards: learners'
// progress is kept under it. An id that was ever used isn't used again.
func (a *API) newRef(cx context.Context, q querier, kind string, data json.RawMessage) (string, error) {
	var d struct {
		Title string `json:"title"`
		Unit  string `json:"unit"`
	}
	if err := json.Unmarshal(data, &d); err != nil {
		return "", errors.New("the form sent something unexpected")
	}
	if strings.TrimSpace(d.Title) == "" {
		return "", errors.New("Title is empty")
	}
	rows, err := q.Query(cx, `SELECT DISTINCT ref FROM content_versions WHERE kind = $1`, kind)
	if err != nil {
		return "", fmt.Errorf("%w: %v", errStorage, err)
	}
	refs, err := pgx.CollectRows(rows, pgx.RowTo[string])
	if err != nil {
		return "", fmt.Errorf("%w: %v", errStorage, err)
	}
	taken := map[string]bool{"new": true}
	for _, x := range refs {
		taken[x] = true
	}
	for _, x := range a.site.base.rows(kind) {
		taken[x.ID] = true
	}
	first := func(prefix string, n int) string {
		for ; taken[prefix+strconv.Itoa(n)]; n++ {
		}
		return prefix + strconv.Itoa(n)
	}
	slug := strings.Trim(notSlug.ReplaceAllString(strings.ToLower(d.Title), "-"), "-")
	if len(slug) > 40 {
		slug = strings.Trim(slug[:40], "-")
	}
	switch kind {
	case kindUnit:
		return first("u-", len(a.site.base.Course.Units)+1), nil
	case kindLesson:
		if d.Unit == "" || len(d.Unit) > 40 {
			return "", errors.New("choose a unit for this lesson")
		}
		return first(d.Unit+"-n", 1), nil
	case kindCourse:
		slug = "c-" + slug
	case kindProject:
		slug = "pj-" + slug
	case kindBadge:
		slug = "b-" + slug
	case kindChallenge:
		slug = "x-" + slug // so it can't look like a project or a course task
	default:
		return "", errors.New("the Python course is a fixed plan: its lessons and tasks can be edited, but not added")
	}
	if slug = strings.TrimSuffix(slug, "-"); !taken[slug] && strings.Contains(slug, "-") {
		return slug, nil
	}
	return first(slug+"-", 2), nil
}

// ---------- Myanmar text ----------

func (a *API) getTranslations(w http.ResponseWriter, r *http.Request) {
	texts := map[string]string{}
	if a.pg != nil {
		cx, cancel := ctx()
		defer cancel()
		rows, err := a.pg.pool.Query(cx, `SELECT en, my FROM content_translations`)
		if err != nil {
			a.fail(w, err)
			return
		}
		var en, my string
		if _, err := pgx.ForEachRow(rows, []any{&en, &my}, func() error { texts[en] = my; return nil }); err != nil {
			a.fail(w, err)
			return
		}
	}
	w.Header().Set("Cache-Control", "no-cache")
	writeJSON(w, http.StatusOK, map[string]any{"texts": texts})
}

// putTranslations adds or changes Myanmar text; an empty one takes it away.
func (a *API) putTranslations(w http.ResponseWriter, r *http.Request, me sessionAccount) {
	var body struct {
		Texts map[string]string `json:"texts"`
	}
	if !readJSONLimit(w, r, &body, maxContent) {
		return
	}
	if len(body.Texts) == 0 || len(body.Texts) > maxTextCount {
		writeErr(w, http.StatusBadRequest, "nothing to change")
		return
	}
	b := &pgx.Batch{}
	for en, my := range body.Texts {
		en, my = strings.TrimSpace(en), strings.TrimSpace(my)
		if en == "" || utf8.RuneCountInString(en) > 8000 || utf8.RuneCountInString(my) > 16_000 {
			writeErr(w, http.StatusBadRequest, "a text is empty or too long")
			return
		}
		if my == "" {
			b.Queue(`DELETE FROM content_translations WHERE en = $1`, en)
			continue
		}
		b.Queue(`INSERT INTO content_translations (en, my, author) VALUES ($1, $2, $3) ON CONFLICT (en) DO UPDATE SET my = $2, author = $3, at = now()`, en, my, me.Username)
	}
	b.Queue(`INSERT INTO admin_log (actor, action, target, detail) VALUES ($1, 'translate', '', $2)`, me.Username, strconv.Itoa(len(body.Texts)))
	cx, cancel := ctx()
	defer cancel()
	if err := pgx.BeginFunc(cx, a.pg.pool, func(tx pgx.Tx) error { return tx.SendBatch(cx, b).Close() }); err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]bool{"ok": true})
}
