package main

import (
	"context"
	"fmt"
	"net/http"
	"time"

	"github.com/jackc/pgx/v5"
)

// Practice missions: each practice category is a mission of three challenges
// with a treasure chest at the end. Everything here is worked out from what the
// learner really solved; only opening a chest is stored (as its XP award).

const XPChest = 25 // opening a mission's chest, once

type missionSetup struct {
	Text  string
	Needs string // a category to practise first; empty: always open
}

// The advanced missions open after some practice in an earlier one, or when the
// learner reaches the same subject on the learning path.
var missionSetups = map[string]missionSetup{
	"fundamentals": {Text: "Take your first steps: print, slice and format text."},
	"types":        {Text: "Tell numbers from text, and turn one into the other."},
	"conditionals": {Text: "Choose the right path with if, elif and else."},
	"loops":        {Text: "Repeat work without repeating yourself."},
	"collections":  {Text: "Store, count and combine data in lists and dictionaries."},
	"functions":    {Text: "Build small machines that you can use again and again."},
	"oop":          {Text: "Design your own objects, with data and actions together."},
	"algorithms":   {Text: "Find the fast way through big problems.", Needs: "collections"},
	"math":         {Text: "Write the vector maths behind every AI model.", Needs: "functions"},
	"data":         {Text: "Shape whole tables of data at once.", Needs: "collections"},
	"ml":           {Text: "Measure, compare and choose models that learn.", Needs: "math"},
	"ai":           {Text: "Build the parts of a neural network by hand.", Needs: "ml"},
}

const missionNeedCount = 2 // challenges to solve in the earlier mission

type MissionNeed struct {
	ID         string `json:"id"`
	Title      string `json:"title"`
	Count      int    `json:"count"`
	Have       int    `json:"have"`
	StageTitle string `json:"stageTitle"` // the other way in: this stage of the learning path
}

type PracticeMission struct {
	ID       string       `json:"id"`
	Title    string       `json:"title"`
	Text     string       `json:"text"`
	Total    int          `json:"total"`
	Solved   int          `json:"solved"`
	Status   string       `json:"status"` // new, started or done
	Locked   bool         `json:"locked"`
	Needs    *MissionNeed `json:"needs,omitempty"` // only while locked
	ChestXP  int          `json:"chestXP"`
	Chest    string       `json:"chest"` // locked, ready or open
	OpenedAt *time.Time   `json:"openedAt,omitempty"`
	stage    string
}

func chestRef(mission string) string { return "chest:" + mission }

// buildMissions is the rule book: no database, so it is easy to test.
func (a *API) buildMissions(statuses map[string]*PracticeStatus, lessons map[string]bool, opened map[string]time.Time) []PracticeMission {
	stageOf := map[string]*PathStage{}
	for i := range a.course.Stages {
		for _, topic := range a.course.Stages[i].Practice {
			stageOf[topic] = &a.course.Stages[i]
		}
	}
	list := make([]PracticeMission, len(a.practice.Categories))
	at := map[string]*PracticeMission{}
	for i, c := range a.practice.Categories {
		list[i] = PracticeMission{ID: c.ID, Title: c.Title, Text: missionSetups[c.ID].Text, Status: "new", ChestXP: XPChest, Chest: "locked"}
		at[c.ID] = &list[i]
	}
	for _, c := range a.practice.Challenges {
		m := at[c.Category]
		if m == nil {
			continue
		}
		m.Total++
		if v := statuses[c.ID]; v != nil {
			m.Status = "started"
			if v.Status == "solved" {
				m.Solved++
			}
		}
	}
	for i := range list {
		m := &list[i]
		if m.Total > 0 && m.Solved == m.Total {
			m.Status, m.Chest = "done", "ready"
		}
		if t, ok := opened[m.ID]; ok {
			m.Chest, m.OpenedAt = "open", &t
		}
		need := at[missionSetups[m.ID].Needs]
		if need == nil || m.Status != "new" || need.Solved >= missionNeedCount {
			continue // open; what was started before stays open
		}
		stage := stageOf[m.ID]
		if stage == nil || a.stageOpen(stage, lessons) {
			continue
		}
		m.Locked = true
		m.Needs = &MissionNeed{ID: need.ID, Title: need.Title, Count: missionNeedCount, Have: need.Solved, StageTitle: stage.Title}
	}
	return list
}

// stageOpen reports whether every stage that this one builds on is finished.
func (a *API) stageOpen(s *PathStage, lessons map[string]bool) bool {
	for _, id := range s.Requires {
		for i := range a.course.Stages {
			if a.course.Stages[i].ID != id {
				continue
			}
			for _, uid := range a.course.Stages[i].Units {
				if !a.course.units[uid].doneIn(lessons) {
					return false
				}
			}
		}
	}
	return true
}

func (a *API) practiceMissions(cx context.Context, id string, statuses map[string]*PracticeStatus) ([]PracticeMission, error) {
	lessons, opened := map[string]bool{}, map[string]time.Time{}
	rows, err := a.pg.pool.Query(cx, `SELECT lesson_id FROM lesson_completions WHERE learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	var ref string
	if _, err := pgx.ForEachRow(rows, []any{&ref}, func() error { lessons[ref] = true; return nil }); err != nil {
		return nil, err
	}
	rows, err = a.pg.pool.Query(cx, `SELECT substr(ref, 7), at FROM xp_events WHERE learner_id = $1 AND reason = 'chest'`, id)
	if err != nil {
		return nil, err
	}
	var at time.Time
	if _, err := pgx.ForEachRow(rows, []any{&ref, &at}, func() error { opened[ref] = at; return nil }); err != nil {
		return nil, err
	}
	return a.buildMissions(statuses, lessons, opened), nil
}

func (a *API) learnerMissions(id string) ([]PracticeMission, error) {
	cx, cancel := ctx()
	defer cancel()
	statuses, err := a.pg.practiceStatuses(cx, id)
	if err != nil {
		return nil, err
	}
	return a.practiceMissions(cx, id, statuses)
}

// missionAllowed answers 403 when the challenge belongs to a locked mission.
// Projects and course tasks have rules of their own.
func (a *API) missionAllowed(w http.ResponseWriter, id string, c *PracticeChallenge) bool {
	if a.practice.byID[c.ID] == nil || missionSetups[c.Category].Needs == "" {
		return true
	}
	list, err := a.learnerMissions(id)
	if err != nil {
		a.fail(w, err)
		return false
	}
	for _, m := range list {
		if m.ID == c.Category && m.Locked {
			writeJSON(w, http.StatusForbidden, map[string]any{"mission": m,
				"error": fmt.Sprintf("Solve %d challenges in %s to open this mission.", m.Needs.Count, m.Needs.Title)})
			return false
		}
	}
	return true
}

// missionAfterSolve tells what a first solve did: the mission's new state, and
// the missions that this very solve opened.
func (a *API) missionAfterSolve(id string, c *PracticeChallenge) (*PracticeMission, []PracticeMission, error) {
	cx, cancel := ctx()
	defer cancel()
	statuses, err := a.pg.practiceStatuses(cx, id)
	if err != nil {
		return nil, nil, err
	}
	now, err := a.practiceMissions(cx, id, statuses)
	if err != nil {
		return nil, nil, err
	}
	statuses[c.ID] = &PracticeStatus{Status: "attempted"}
	before, err := a.practiceMissions(cx, id, statuses)
	if err != nil {
		return nil, nil, err
	}
	var mine *PracticeMission
	var unlocked []PracticeMission
	for i := range now {
		if now[i].ID == c.Category {
			mine = &now[i]
		}
		if before[i].Locked && !now[i].Locked {
			unlocked = append(unlocked, now[i])
		}
	}
	return mine, unlocked, nil
}

// openChest pays a finished mission's bonus, once.
func (a *API) openChest(w http.ResponseWriter, r *http.Request) {
	if !a.practiceReady(w) {
		return
	}
	var body struct {
		Learner string `json:"learner"`
		TZ      string `json:"tz"`
	}
	if !a.learnerBody(w, r, &body, &body.Learner) {
		return
	}
	list, err := a.learnerMissions(body.Learner)
	if err != nil {
		a.fail(w, err)
		return
	}
	var m *PracticeMission
	for i := range list {
		if list[i].ID == r.PathValue("mid") {
			m = &list[i]
		}
	}
	switch {
	case m == nil:
		writeErr(w, http.StatusNotFound, "no such mission")
		return
	case m.Chest == "locked":
		writeErr(w, http.StatusConflict, "Solve every challenge of this mission first.")
		return
	}
	paid := false
	res, err := a.pg.activity(a.course, body.Learner, tzParam(body.TZ), func(cx context.Context, tx pgx.Tx, _ *academyRaw, today Day) error {
		tag, err := tx.Exec(cx, `INSERT INTO xp_events (learner_id, amount, reason, ref, day) VALUES ($1, $2, 'chest', $3, $4) ON CONFLICT DO NOTHING`,
			body.Learner, XPChest, chestRef(m.ID), dayT(today))
		paid = tag.RowsAffected() == 1
		return err
	})
	if err != nil {
		a.fail(w, err)
		return
	}
	xp := 0
	if paid {
		xp = XPChest
	}
	m.Chest = "open"
	writeJSON(w, http.StatusOK, map[string]any{"mission": m, "xp": xp, "earned": res.Earned, "summary": res.Summary})
}
