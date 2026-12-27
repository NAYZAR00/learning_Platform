package main

import (
	"context"
	"fmt"
	"math/rand"
	"net/http"
	"slices"
	"strings"
	"time"

	"github.com/jackc/pgx/v5"
)

// Notifications are worked out from what is already saved (badges, missions,
// XP and finished lessons), so nothing has to be written when something
// happens. Only the time the learner last read them is stored.

type Notification struct {
	ID     string    `json:"id"`
	Kind   string    `json:"kind"` // badge, mission, level, stage, chest, streak, review, news
	Title  string    `json:"title"`
	Text   string    `json:"text"`
	Icon   string    `json:"icon"`
	To     string    `json:"to"`
	At     time.Time `json:"at"`
	Unread bool      `json:"unread"`
}

const maxNotifications = 20

func (a *API) worldRoutes(mux *http.ServeMux) {
	mux.HandleFunc("GET /api/academy/notifications", a.getNotifications)
	mux.HandleFunc("POST /api/academy/notifications/read", a.readNotifications)
	mux.HandleFunc("GET /api/academy/miniquiz", a.getMiniQuiz)
	mux.HandleFunc("POST /api/academy/miniquiz", a.finishMiniQuiz)
}

func (a *API) notifications(cx context.Context, id string, loc *time.Location) ([]Notification, error) {
	out := []Notification{}
	var seen time.Time
	err := a.pg.pool.QueryRow(cx, `SELECT notifications_seen_at FROM learners WHERE id = $1`, id).Scan(&seen)
	if err == pgx.ErrNoRows {
		return out, nil
	}
	if err != nil {
		return nil, err
	}
	raw, err := loadAcademy(cx, a.pg.pool, id)
	if err != nil {
		return nil, err
	}
	now := time.Now()
	today := dayOf(now, loc)

	for _, d := range a.course.badges() {
		if at, ok := raw.badges[d.ID]; ok {
			out = append(out, Notification{ID: "badge:" + d.ID, Kind: "badge", Title: "New badge: " + d.Title, Text: d.Description, Icon: d.Icon, To: "/achievements", At: at})
		}
	}

	rows, err := a.pg.pool.Query(cx, `SELECT reason, ref, amount, at FROM xp_events WHERE learner_id = $1 ORDER BY at, id`, id)
	if err != nil {
		return nil, err
	}
	var reason, ref string
	var amount, total int
	var at time.Time
	if _, err := pgx.ForEachRow(rows, []any{&reason, &ref, &amount, &at}, func() error {
		was := LevelFor(total)
		total += amount
		if lvl := LevelFor(total); lvl > was {
			out = append(out, Notification{ID: fmt.Sprintf("level:%d", lvl), Kind: "level", Title: fmt.Sprintf("You reached level %d", lvl),
				Text: "Every lesson, challenge and mission brings the next one closer.", Icon: "bolt", To: "/achievements", At: at})
		}
		if reason == "mission" {
			out = append(out, Notification{ID: ref, Kind: "mission", Title: "Mission complete", Text: fmt.Sprintf("You earned %d XP.", amount), Icon: "target", To: "/", At: at})
		}
		return nil
	}); err != nil {
		return nil, err
	}

	// A stage is finished with the last of its steps, and opens with the last
	// of the stages it builds on.
	first := map[string]time.Time{}
	rows, err = a.pg.pool.Query(cx, `SELECT lesson_id, first_at FROM lesson_completions WHERE learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	if _, err := pgx.ForEachRow(rows, []any{&ref, &at}, func() error { first[ref] = at; return nil }); err != nil {
		return nil, err
	}
	finished := map[string]time.Time{}
	for _, s := range a.course.Stages {
		var last time.Time
		for _, uid := range s.Units {
			for _, l := range a.course.units[uid].Lessons {
				t, ok := first[l.ID]
				if !ok {
					last = now.Add(time.Hour)
				} else if t.After(last) {
					last = t
				}
			}
		}
		if !last.IsZero() && last.Before(now) {
			finished[s.ID] = last
			out = append(out, Notification{ID: "done:" + s.ID, Kind: "stage", Title: "World finished: " + s.Title, Text: "Try one of its coding challenges, or build a project with it.", Icon: "trophy", To: "/path#" + s.ID, At: last})
		}
	}
	for _, s := range a.course.Stages {
		var opened time.Time
		all := len(s.Requires) > 0 && len(s.Units) > 0
		for _, need := range s.Requires {
			t, ok := finished[need]
			all = all && ok
			if t.After(opened) {
				opened = t
			}
		}
		if all {
			out = append(out, Notification{ID: "open:" + s.ID, Kind: "stage", Title: "New world unlocked: " + s.Title, Text: s.Text, Icon: s.Icon, To: "/path#" + s.ID, At: opened})
		}
	}

	// Chests that wait to be opened, since the last challenge of the mission.
	if a.practice != nil {
		statuses, err := a.pg.practiceStatuses(cx, id)
		if err != nil {
			return nil, err
		}
		missions, err := a.practiceMissions(cx, id, statuses)
		if err != nil {
			return nil, err
		}
		for _, m := range missions {
			if m.Chest != "ready" {
				continue
			}
			var last time.Time
			for _, c := range a.practice.Challenges {
				if v := statuses[c.ID]; c.Category == m.ID && v != nil && v.SolvedAt != nil && v.SolvedAt.After(last) {
					last = *v.SolvedAt
				}
			}
			out = append(out, Notification{ID: chestRef(m.ID), Kind: "chest", Title: "Treasure chest ready: " + m.Title, Text: fmt.Sprintf("Open it for %d XP.", m.ChestXP), Icon: "chest", To: "/practice?topic=" + m.ID, At: last})
		}
	}

	news, err := a.pg.announcements(cx, false)
	if err != nil {
		return nil, err
	}
	for _, n := range news {
		out = append(out, Notification{ID: fmt.Sprintf("news:%d", n.ID), Kind: "news", Title: n.Title, Text: n.Text, Icon: "bell", To: "", At: n.CreatedAt})
	}

	rows, err = a.pg.pool.Query(cx, `SELECT s.challenge_id, v.verdict, v.at FROM submission_reviews v JOIN practice_submissions s ON s.id = v.submission_id WHERE s.learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	var verdict string
	if _, err := pgx.ForEachRow(rows, []any{&ref, &verdict, &at}, func() error {
		text := "Your work looks good. Open it to read the review."
		if verdict == "changes" {
			text = "There is something to improve. Open it to read the review."
		}
		to := "/practice/c/" + ref
		if strings.HasPrefix(ref, "pj-") {
			to = "/projects/" + ref
		} else if strings.HasPrefix(ref, "py-m") {
			to = "/course/task/" + ref
		}
		out = append(out, Notification{ID: "review:" + ref + at.Format(time.RFC3339), Kind: "review", Title: "Feedback on " + a.challengeTitle(ref), Text: text, Icon: "chat", To: to + "#history", At: at})
		return nil
	}); err != nil {
		return nil, err
	}

	if n, active := Streak(raw.active, raw.frozen, today); n > 0 && !active {
		midnight, _ := time.ParseInLocation(dayFmt, today, loc)
		out = append(out, Notification{ID: "streak:" + today, Kind: "streak", Title: fmt.Sprintf("Keep your %d-day streak", n), Text: "Finish one lesson before midnight.", Icon: "flame", To: "/", At: midnight})
	}

	slices.SortStableFunc(out, func(x, y Notification) int { return y.At.Compare(x.At) })
	out = out[:min(len(out), maxNotifications)]
	for i := range out {
		out[i].Unread = out[i].At.After(seen)
	}
	return out, nil
}

func (a *API) getNotifications(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	id := r.URL.Query().Get("learner")
	if !idRe.MatchString(id) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	cx, cancel := ctx()
	defer cancel()
	list, err := a.notifications(cx, id, tzParam(r.URL.Query().Get("tz")))
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"items": list})
}

// learnerBody reads a request that names a learner, and checks the id.
func (a *API) learnerBody(w http.ResponseWriter, r *http.Request, v any, id *string) bool {
	if !a.academyReady(w) || !readJSON(w, r, v) {
		return false
	}
	if !idRe.MatchString(*id) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return false
	}
	return true
}

func (a *API) readNotifications(w http.ResponseWriter, r *http.Request) {
	var body struct {
		Learner string `json:"learner"`
	}
	if !a.learnerBody(w, r, &body, &body.Learner) {
		return
	}
	cx, cancel := ctx()
	defer cancel()
	if _, err := a.pg.pool.Exec(cx, `UPDATE learners SET notifications_seen_at = now() WHERE id = $1`, body.Learner); err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]bool{"ok": true})
}

// ---------- The mini quiz ----------

const miniQuizSize = 3

// miniQuizModule picks today's topic from the course modules at the level the
// learner has reached, so a beginner isn't asked about classes.
func (a *API) miniQuizModule(unitsDone int, day Day) *pyModule {
	reach := min(2+unitsDone, len(a.py.Modules))
	t, _ := time.Parse(dayFmt, day)
	return a.py.Modules[rand.New(rand.NewSource(t.Unix())).Intn(reach)]
}

func (a *API) getMiniQuiz(w http.ResponseWriter, r *http.Request) {
	if !a.pyReady(w) {
		return
	}
	id := r.URL.Query().Get("learner")
	if !idRe.MatchString(id) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	cx, cancel := ctx()
	defer cancel()
	raw, err := loadAcademy(cx, a.pg.pool, id)
	if err != nil {
		a.fail(w, err)
		return
	}
	day := dayOf(time.Now(), tzParam(r.URL.Query().Get("tz")))
	m := a.miniQuizModule(a.course.UnitsDone(raw.done), day)
	writeJSON(w, http.StatusOK, map[string]any{"module": m.ID, "number": m.Number, "title": m.Title, "day": day,
		"questions": a.py.quickQuestions(m.ID, miniQuizSize, day), "done": raw.today(day).Quizzes > 0})
}

// finishMiniQuiz grades the answers and records the quiz once a day.
func (a *API) finishMiniQuiz(w http.ResponseWriter, r *http.Request) {
	if !a.pyReady(w) {
		return
	}
	var body struct {
		Learner string `json:"learner"`
		TZ      string `json:"tz"`
		Module  string `json:"module"`
		Answers []int  `json:"answers"`
	}
	if !a.learnerBody(w, r, &body, &body.Learner) {
		return
	}
	if a.py.module[body.Module] == nil {
		writeErr(w, http.StatusNotFound, "no such module")
		return
	}
	loc := tzParam(body.TZ)
	qs := a.py.quickQuestions(body.Module, miniQuizSize, dayOf(time.Now(), loc))
	if len(body.Answers) != len(qs) {
		writeErr(w, http.StatusBadRequest, "answer every question first")
		return
	}
	right := 0
	for i, q := range qs {
		if body.Answers[i] == q.Answer {
			right++
		}
	}
	res, err := a.pg.activity(a.course, body.Learner, loc, func(cx context.Context, tx pgx.Tx, _ *academyRaw, today Day) error {
		tag, err := tx.Exec(cx, `INSERT INTO mini_quizzes (learner_id, day, score, total) VALUES ($1, $2, $3, $4) ON CONFLICT DO NOTHING`, body.Learner, dayT(today), right, len(qs))
		if err != nil || tag.RowsAffected() == 0 || right == 0 {
			return err
		}
		_, err = tx.Exec(cx, `INSERT INTO xp_events (learner_id, amount, reason, ref, day) VALUES ($1, $2, 'exercise', $3, $4)`, body.Learner, right*XPExercise, "miniquiz:"+today, dayT(today))
		return err
	})
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"score": right, "total": len(qs), "earned": res.Earned, "summary": res.Summary})
}
