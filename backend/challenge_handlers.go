package main

import (
	"errors"
	"net/http"
	"sort"
	"strings"
	"time"
)

const maxCodeBytes = 20000

// LearnerView is a learner plus the numbers worked out from their solves.
type LearnerView struct {
	Learner
	Points   int    `json:"points"`
	Rank     string `json:"rank"`
	NextRank int    `json:"nextRank"` // points needed for the next rank; 0 at the top
}

func (a *API) view(l Learner) LearnerView {
	p := a.points(l)
	rank, next := rankFor(p)
	return LearnerView{Learner: l, Points: p, Rank: rank, NextRank: next}
}

func (a *API) points(l Learner) int {
	p := 0
	for id := range l.Solved {
		if c := a.challengeByID[id]; c != nil {
			p += c.Points
		}
	}
	return p
}

func displayName(l Learner) string {
	if l.Nickname != "" {
		return l.Nickname
	}
	return "Anonymous learner"
}

type challengeSummary struct {
	ID       string `json:"id"`
	Stage    string `json:"stage"`
	Title    string `json:"title"`
	Level    int    `json:"level"`
	Points   int    `json:"points"`
	SolvedBy int    `json:"solvedBy"`
}

func (a *API) listChallenges(w http.ResponseWriter, r *http.Request) {
	counts, err := a.store.SolvedCounts()
	if err != nil {
		a.fail(w, err)
		return
	}
	out := make([]challengeSummary, 0, len(a.challenges))
	for _, c := range a.challenges {
		out = append(out, challengeSummary{c.ID, c.Stage, c.Title, c.Level, c.Points, counts[c.ID]})
	}
	writeJSON(w, http.StatusOK, out)
}

func (a *API) getChallenge(w http.ResponseWriter, r *http.Request) {
	c := a.challengeByID[r.PathValue("cid")]
	if c == nil {
		writeErr(w, http.StatusNotFound, "unknown challenge")
		return
	}
	writeJSON(w, http.StatusOK, c)
}

// solve records a passing attempt. The tests run in the browser, so the
// server trusts the client here: fine for practice, not for prizes.
func (a *API) solve(w http.ResponseWriter, r *http.Request) {
	id, ok := a.learnerID(w, r)
	if !ok {
		return
	}
	c := a.challengeByID[r.PathValue("cid")]
	if c == nil {
		writeErr(w, http.StatusNotFound, "unknown challenge")
		return
	}
	var body struct {
		Code string `json:"code"`
	}
	if !readJSONLimit(w, r, &body, maxCodeBytes+1024) {
		return
	}
	code := strings.TrimRight(body.Code, " \n\t")
	if code == "" || len(code) > maxCodeBytes {
		writeErr(w, http.StatusBadRequest, "code must be 1 to 20000 characters")
		return
	}
	before, err := a.store.Get(id)
	if err != nil {
		a.fail(w, err)
		return
	}
	l, err := a.store.Solve(id, c.ID, code)
	if err != nil {
		a.respond(w, l, err)
		return
	}
	// The first solve also earns Python Academy XP.
	if _, solvedBefore := before.Solved[c.ID]; !solvedBefore && a.pg != nil && a.course != nil {
		if _, err := a.pg.AwardCodeChallenge(a.course, id, c.ID, a.pg.LearnerTZ(id)); err != nil {
			a.fail(w, err)
			return
		}
	}
	writeJSON(w, http.StatusOK, a.view(l))
}

type solutionView struct {
	ID        string    `json:"id"`
	Nickname  string    `json:"nickname"`
	Code      string    `json:"code"`
	Votes     int       `json:"votes"`
	Mine      bool      `json:"mine"`
	VotedByMe bool      `json:"votedByMe"`
	At        time.Time `json:"at"`
}

// listSolutions shows everyone's solutions, but only to learners who solved it.
func (a *API) listSolutions(w http.ResponseWriter, r *http.Request) {
	c := a.challengeByID[r.PathValue("cid")]
	if c == nil {
		writeErr(w, http.StatusNotFound, "unknown challenge")
		return
	}
	me := r.URL.Query().Get("learner")
	if !idRe.MatchString(me) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	l, err := a.store.Get(me)
	if err != nil {
		a.fail(w, err)
		return
	}
	if _, solved := l.Solved[c.ID]; !solved {
		writeErr(w, http.StatusForbidden, "solve this challenge to see other solutions")
		return
	}
	all, err := a.store.All()
	if err != nil {
		a.fail(w, err)
		return
	}
	sols, err := a.store.Solutions(c.ID)
	if err != nil {
		a.fail(w, err)
		return
	}
	out := make([]solutionView, 0, len(sols))
	for _, s := range sols {
		out = append(out, solutionView{
			ID: s.ID, Nickname: displayName(all[s.Learner]), Code: s.Code, Votes: len(s.Votes),
			Mine: s.Learner == me, VotedByMe: s.Votes[me], At: s.At,
		})
	}
	sort.Slice(out, func(i, j int) bool {
		if out[i].Votes != out[j].Votes {
			return out[i].Votes > out[j].Votes
		}
		return out[i].At.Before(out[j].At)
	})
	writeJSON(w, http.StatusOK, out)
}

func (a *API) vote(w http.ResponseWriter, r *http.Request) {
	c := a.challengeByID[r.PathValue("cid")]
	if c == nil {
		writeErr(w, http.StatusNotFound, "unknown challenge")
		return
	}
	var body struct {
		Learner string `json:"learner"`
		Up      bool   `json:"up"`
	}
	if !readJSON(w, r, &body) {
		return
	}
	if !idRe.MatchString(body.Learner) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	voter, err := a.store.Get(body.Learner)
	if err != nil {
		a.fail(w, err)
		return
	}
	if _, solved := voter.Solved[c.ID]; !solved {
		writeErr(w, http.StatusForbidden, "solve this challenge before voting")
		return
	}
	err = a.store.Vote(c.ID, r.PathValue("sid"), body.Learner, body.Up)
	switch {
	case errors.Is(err, ErrNotFound):
		writeErr(w, http.StatusNotFound, "unknown solution")
	case errors.Is(err, ErrOwnVote):
		writeErr(w, http.StatusBadRequest, err.Error())
	case err != nil:
		a.fail(w, err)
	default:
		writeJSON(w, http.StatusOK, map[string]bool{"ok": true})
	}
}

type leaderRow struct {
	Position int    `json:"position"`
	Nickname string `json:"nickname"`
	Points   int    `json:"points"`
	Solved   int    `json:"solved"`
	Rank     string `json:"rank"`
	Me       bool   `json:"me"`
}

// leaderboard lists the top 20 learners with points, plus the caller's own row.
func (a *API) leaderboard(w http.ResponseWriter, r *http.Request) {
	me := r.URL.Query().Get("learner")
	type entry struct {
		id      string
		l       Learner
		points  int
		lastWin time.Time
	}
	learners, err := a.store.All()
	if err != nil {
		a.fail(w, err)
		return
	}
	var list []entry
	for id, l := range learners {
		p := a.points(l)
		if p == 0 {
			continue
		}
		var last time.Time
		for _, t := range l.Solved {
			if t.After(last) {
				last = t
			}
		}
		list = append(list, entry{id, l, p, last})
	}
	// More points first; on a tie, whoever got there first.
	sort.Slice(list, func(i, j int) bool {
		if list[i].points != list[j].points {
			return list[i].points > list[j].points
		}
		return list[i].lastWin.Before(list[j].lastWin)
	})
	row := func(i int) leaderRow {
		e := list[i]
		rank, _ := rankFor(e.points)
		return leaderRow{i + 1, displayName(e.l), e.points, len(e.l.Solved), rank, e.id == me}
	}
	top := []leaderRow{}
	var mine *leaderRow
	for i := range list {
		if i < 20 {
			top = append(top, row(i))
		}
		if list[i].id == me {
			r := row(i)
			mine = &r
		}
	}
	writeJSON(w, http.StatusOK, map[string]any{"top": top, "me": mine, "total": len(list)})
}
