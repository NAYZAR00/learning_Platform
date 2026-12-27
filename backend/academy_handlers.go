package main

import (
	"errors"
	"net/http"
	"time"
)

// EnableAcademy turns on the Python Academy endpoints. They need PostgreSQL;
// without it they answer 503.
func (a *API) EnableAcademy(pg *PGStore, c *Course) {
	a.pg, a.course = pg, c
}

func (a *API) academyRoutes(mux *http.ServeMux) {
	mux.HandleFunc("GET /api/academy/course", a.getCourse)
	mux.HandleFunc("GET /api/academy/me", a.getSummary)
	mux.HandleFunc("GET /api/academy/lessons/{lid}", a.getLesson)
	mux.HandleFunc("POST /api/academy/lessons/{lid}/complete", a.completeLesson)
	mux.HandleFunc("POST /api/academy/lessons/{lid}/wrong", a.wrongAnswer)
	mux.HandleFunc("GET /api/academy/leaderboard", a.xpLeaderboard)
	mux.HandleFunc("GET /api/academy/tutor", a.getTutor)
	mux.HandleFunc("POST /api/academy/lessons/{lid}/tutor", a.askTutor)
}

func (a *API) academyReady(w http.ResponseWriter) bool {
	if a.pg == nil || a.course == nil {
		writeErr(w, http.StatusServiceUnavailable, "Python Academy needs PostgreSQL: set DATABASE_URL")
		return false
	}
	return true
}

// tzParam reads an IANA time zone such as "Asia/Yangon"; bad or missing means UTC.
func tzParam(name string) *time.Location {
	if name == "" || len(name) > 64 {
		return time.UTC
	}
	loc, err := time.LoadLocation(name)
	if err != nil {
		return time.UTC
	}
	return loc
}

func (a *API) getCourse(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	w.Header().Set("Cache-Control", "no-cache")
	writeJSON(w, http.StatusOK, a.course)
}

func (a *API) getSummary(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	id := r.URL.Query().Get("learner")
	if !idRe.MatchString(id) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	s, err := a.pg.Summary(a.course, id, tzParam(r.URL.Query().Get("tz")))
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, s)
}

func (a *API) completeLesson(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	var body struct {
		Learner string `json:"learner"`
		TZ      string `json:"tz"`
		Correct int    `json:"correct"` // exercises answered correctly
		Total   int    `json:"total"`   // exercises in the lesson
	}
	if !readJSON(w, r, &body) {
		return
	}
	if !idRe.MatchString(body.Learner) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	if body.Total < 0 || body.Total > 30 || body.Correct < 0 || body.Correct > body.Total {
		writeErr(w, http.StatusBadRequest, "correct must be between 0 and total, and total at most 30")
		return
	}
	res, err := a.pg.CompleteLesson(a.course, body.Learner, r.PathValue("lid"), body.Correct, body.Total, tzParam(body.TZ))
	switch {
	case errors.Is(err, ErrNotFound):
		writeErr(w, http.StatusNotFound, "unknown lesson")
	case errors.Is(err, ErrLocked):
		writeErr(w, http.StatusForbidden, err.Error())
	case err != nil:
		a.fail(w, err)
	default:
		writeJSON(w, http.StatusOK, res)
	}
}

func (a *API) xpLeaderboard(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	top, me, err := a.pg.WeeklyLeaderboard(r.URL.Query().Get("learner"), tzParam(r.URL.Query().Get("tz")))
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"top": top, "me": me})
}

func (a *API) getLesson(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	id := r.URL.Query().Get("learner")
	if !idRe.MatchString(id) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	screen, err := a.pg.LessonScreen(a.course, id, r.PathValue("lid"))
	switch {
	case errors.Is(err, ErrNotFound):
		writeErr(w, http.StatusNotFound, "this lesson isn't written yet")
	case errors.Is(err, ErrLocked):
		writeErr(w, http.StatusForbidden, err.Error())
	case err != nil:
		a.fail(w, err)
	default:
		writeJSON(w, http.StatusOK, screen)
	}
}

// wrongAnswer costs a heart (not when practising a finished lesson).
func (a *API) wrongAnswer(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	var body struct {
		Learner string `json:"learner"`
	}
	if !readJSON(w, r, &body) {
		return
	}
	if !idRe.MatchString(body.Learner) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	h, err := a.pg.LoseHeart(a.course, body.Learner, r.PathValue("lid"))
	switch {
	case errors.Is(err, ErrNotFound):
		writeErr(w, http.StatusNotFound, "unknown lesson")
	case errors.Is(err, ErrNoHearts):
		writeJSON(w, http.StatusConflict, map[string]any{"error": err.Error(), "hearts": h})
	case err != nil:
		a.fail(w, err)
	default:
		writeJSON(w, http.StatusOK, map[string]any{"hearts": h})
	}
}
