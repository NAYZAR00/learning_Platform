package main

import (
	"context"
	_ "embed"
	"encoding/json"
	"fmt"
	"math"
	"net/http"
	"slices"
	"sort"
	"strings"
	"time"

	"github.com/jackc/pgx/v5"
)

// ---------- Real-world projects ----------

// Written in content/projects.py and checked by content/verify_projects.py.
//
//go:embed data/projects.json
var projectsJSON []byte

const (
	projectCategory = "project"
	CapstoneID      = "pj-capstone"
)

var projectXP = map[string]int{"easy": 40, "medium": 60, "hard": 100}

func loadProjects() (map[string]*PracticeChallenge, error) {
	var list []*PracticeChallenge
	if err := json.Unmarshal(projectsJSON, &list); err != nil {
		return nil, fmt.Errorf("data/projects.json: %w", err)
	}
	out := map[string]*PracticeChallenge{}
	for i, p := range list {
		if projectXP[p.Difficulty] == 0 || p.Solution == "" || p.TestsCode == "" || len(p.Project) == 0 || out[p.ID] != nil {
			return nil, fmt.Errorf("project %q is incomplete or appears twice", p.ID)
		}
		p.Position, p.Category, p.Kind, p.XP = i, projectCategory, projectCategory, projectXP[p.Difficulty]
		out[p.ID] = p
	}
	return out, nil
}

type projectCard struct {
	ID         string     `json:"id"`
	Title      string     `json:"title"`
	Difficulty string     `json:"difficulty"`
	XP         int        `json:"xp"`
	Text       string     `json:"text"`
	Area       string     `json:"area,omitempty"`
	Hours      int        `json:"hours,omitempty"`
	Needs      []string   `json:"needs,omitempty"`  // units to finish first (advice, not a lock)
	Module     int        `json:"module,omitempty"` // for projects of a course module
	Locked     bool       `json:"locked,omitempty"`
	Status     string     `json:"status"` // "", "attempted" or "solved"
	SolvedAt   *time.Time `json:"solvedAt,omitempty"`
	Code       string     `json:"code,omitempty"` // the latest solution that passed
}

func (a *API) projectCards(cx context.Context, id string) (real, course []projectCard, err error) {
	statuses, err := a.pg.practiceStatuses(cx, id)
	if err != nil {
		return nil, nil, err
	}
	rows, err := a.pg.pool.Query(cx, `SELECT DISTINCT ON (challenge_id) challenge_id, code FROM practice_submissions
		WHERE learner_id = $1 AND mode = 'submit' AND ok AND (challenge_id LIKE 'pj-%' OR challenge_id LIKE 'py-m%-project')
		ORDER BY challenge_id, at DESC`, id)
	if err != nil {
		return nil, nil, err
	}
	codes := map[string]string{}
	var cid, code string
	if _, err = pgx.ForEachRow(rows, []any{&cid, &code}, func() error { codes[cid] = code; return nil }); err != nil {
		return nil, nil, err
	}
	fill := func(c projectCard) projectCard {
		if st := statuses[c.ID]; st != nil {
			c.Status, c.SolvedAt, c.Code = st.Status, st.SolvedAt, codes[c.ID]
		}
		return c
	}
	real, course = make([]projectCard, len(a.projects)), []projectCard{}
	for _, p := range a.projects {
		var about struct {
			Text  string   `json:"text"`
			Area  string   `json:"area"`
			Hours int      `json:"hours"`
			Needs []string `json:"needs"`
		}
		if err := json.Unmarshal(p.Project, &about); err != nil {
			return nil, nil, err
		}
		real[p.Position] = fill(projectCard{ID: p.ID, Title: p.Title, Difficulty: p.Difficulty, XP: p.XP, Text: about.Text, Area: about.Area, Hours: about.Hours, Needs: about.Needs})
	}
	if a.py != nil {
		prog, err := loadPyProgress(cx, a.pg.pool, id)
		if err != nil {
			return nil, nil, err
		}
		for _, m := range a.py.Modules {
			if t := a.py.Tasks[a.py.Projects[m.ID]]; t != nil {
				course = append(course, fill(projectCard{ID: t.ID, Title: t.Title, Difficulty: t.Difficulty, XP: t.XP, Text: t.Description,
					Module: m.Number, Locked: !a.py.assessmentsUnlocked(prog, m.ID)}))
			}
		}
	}
	return real, course, nil
}

func (a *API) insightRoutes(mux *http.ServeMux) {
	mux.HandleFunc("GET /api/projects", a.listProjects)
	mux.HandleFunc("GET /api/academy/insights", a.getInsights)
}

func (a *API) listProjects(w http.ResponseWriter, r *http.Request) {
	if !a.academyReady(w) {
		return
	}
	id, ok := a.practiceLearner(w, r)
	if !ok {
		return
	}
	cx, cancel := ctx()
	defer cancel()
	real, course, err := a.projectCards(cx, id)
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"projects": real, "course": course, "runner": a.runner != nil})
}

// ---------- What a learner is good at, and what to do next ----------

// Skill is one stage of the curriculum in numbers. Accuracy is the average
// best score of its lessons and quizzes, or null before the first one.
type Skill struct {
	Stage      string `json:"stage"`
	Title      string `json:"title"`
	Steps      int    `json:"steps"`
	StepsDone  int    `json:"stepsDone"`
	Coding     int    `json:"coding"`
	CodingDone int    `json:"codingDone"`
	Accuracy   *int   `json:"accuracy"`
}

type QuizResult struct {
	Title  string    `json:"title"`
	Where  string    `json:"where"`
	Score  int       `json:"score"`
	Passed bool      `json:"passed"`
	At     time.Time `json:"at"`
}

// Suggestion is something to do, with the reason in a sentence.
type Suggestion struct {
	Kind   string `json:"kind"` // review, lesson, course or practice
	Title  string `json:"title"`
	Where  string `json:"where"`
	To     string `json:"to"`
	Reason string `json:"reason"`
}

type HistoryItem struct {
	Title string    `json:"title"`
	Kind  string    `json:"kind"` // lesson, challenge, project, exam or goal
	XP    int       `json:"xp"`
	At    time.Time `json:"at"`
}

type Insights struct {
	Skills  []Skill `json:"skills"`
	Quizzes struct {
		Taken   int          `json:"taken"`
		Passed  int          `json:"passed"`
		Average *int         `json:"average"`
		Recent  []QuizResult `json:"recent"` // newest first
	} `json:"quizzes"`
	Weak      []Suggestion  `json:"weak"`      // what went badly, worst first
	Recommend []Suggestion  `json:"recommend"` // what to do next, best first
	History   []HistoryItem `json:"history"`   // newest first
}

const weakBelow = 70 // percent: a lesson with a lower best score is worth another try

type weakItem struct {
	score int
	Suggestion
}

func (a *API) insights(cx context.Context, id string, loc *time.Location) (*Insights, error) {
	r, err := loadAcademy(cx, a.pg.pool, id)
	if err != nil {
		return nil, err
	}
	prog := &pyProgress{}
	if a.py != nil {
		if prog, err = loadPyProgress(cx, a.pg.pool, id); err != nil {
			return nil, err
		}
	}
	code, err := a.pg.PracticeStats(a.practice, id, loc)
	if err != nil {
		return nil, err
	}
	best := map[string]int{} // best score of each path lesson
	rows, err := a.pg.pool.Query(cx, `SELECT lesson_id, best_score FROM lesson_completions WHERE learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	var ref string
	var score int
	if _, err := pgx.ForEachRow(rows, []any{&ref, &score}, func() error { best[ref] = score; return nil }); err != nil {
		return nil, err
	}

	out := &Insights{Skills: []Skill{}, Weak: []Suggestion{}, Recommend: []Suggestion{}, History: []HistoryItem{}}
	out.Quizzes.Recent = []QuizResult{}
	var weak []weakItem
	moduleStage := map[string]int{} // course module -> stage that lists it first (or 0, the foundations)
	for i, st := range a.course.Stages {
		for _, t := range st.Topics {
			if _, ok := moduleStage[t.Module]; !ok && t.Module != "" {
				moduleStage[t.Module] = i
			}
		}
	}

	// Skills: the path, course quizzes and coding challenges of each stage.
	for i, st := range a.course.Stages {
		if len(st.Units) == 0 {
			continue
		}
		s := Skill{Stage: st.ID, Title: st.Title}
		sum, n := 0, 0
		for _, uid := range st.Units {
			u := a.course.units[uid]
			for _, l := range u.Lessons {
				s.Steps++
				if !r.done[l.ID] {
					continue
				}
				s.StepsDone++
				sum, n = sum+best[l.ID], n+1
				if best[l.ID] < weakBelow {
					weak = append(weak, weakItem{best[l.ID], Suggestion{"review", l.Title, fmt.Sprintf("Unit %d", u.Number), "/lesson/" + l.ID, fmt.Sprintf("You got %d%% right", best[l.ID])}})
				}
			}
		}
		for ref, row := range prog.rows["quiz"] {
			l := a.py.lessons[ref]
			if l == nil || moduleStage[l.Module] != i {
				continue
			}
			got := int(math.Round(row.Best))
			sum, n = sum+got, n+1
			if !row.passed() {
				weak = append(weak, weakItem{got, Suggestion{"review", l.Title, fmt.Sprintf("Module %d", a.py.module[l.Module].Number), "/course/lesson/" + ref, fmt.Sprintf("You got %d%% right", got)}})
			}
		}
		for _, topic := range st.Practice {
			for _, t := range code.Topics {
				if t.ID == topic {
					s.Coding, s.CodingDone = s.Coding+t.Total, s.CodingDone+t.Solved
				}
			}
		}
		if n > 0 {
			v := int(math.Round(float64(sum) / float64(n)))
			s.Accuracy = &v
		}
		out.Skills = append(out.Skills, s)
	}
	for _, t := range code.Weak {
		weak = append(weak, weakItem{int(t.SuccessRate * 100), Suggestion{"practice", t.Title, "Practice Missions", "/practice?topic=" + t.ID, t.Reason}})
	}
	sort.Slice(weak, func(i, j int) bool {
		if weak[i].score != weak[j].score {
			return weak[i].score < weak[j].score
		}
		return weak[i].To < weak[j].To
	})
	for _, w := range weak[:min(len(weak), 6)] {
		out.Weak = append(out.Weak, w.Suggestion)
	}

	if err := a.quizResults(cx, id, out); err != nil {
		return nil, err
	}
	if err := a.history(cx, id, out); err != nil {
		return nil, err
	}
	missions, err := a.practiceMissions(cx, id, code.Statuses)
	if err != nil {
		return nil, err
	}
	a.recommend(r, prog, code, missions, out)
	return out, nil
}

func (a *API) quizResults(cx context.Context, id string, out *Insights) error {
	var avg *float64
	if err := a.pg.pool.QueryRow(cx, `SELECT count(*), count(*) FILTER (WHERE passed), avg(score) FROM course_attempts
		WHERE learner_id = $1 AND kind IN ('quiz', 'exam')`, id).Scan(&out.Quizzes.Taken, &out.Quizzes.Passed, &avg); err != nil {
		return err
	}
	if avg != nil {
		v := int(math.Round(*avg))
		out.Quizzes.Average = &v
	}
	rows, err := a.pg.pool.Query(cx, `SELECT kind, ref, score, passed, at FROM course_attempts
		WHERE learner_id = $1 AND kind IN ('quiz', 'exam') ORDER BY at DESC, id DESC LIMIT 10`, id)
	if err != nil {
		return err
	}
	var kind, ref string
	var score float32
	var q QuizResult
	_, err = pgx.ForEachRow(rows, []any{&kind, &ref, &score, &q.Passed, &q.At}, func() error {
		title, where := a.courseTitle(kind, ref)
		out.Quizzes.Recent = append(out.Quizzes.Recent, QuizResult{title, where, int(math.Round(float64(score))), q.Passed, q.At})
		return nil
	})
	return err
}

// courseTitle names a quiz, exam, test or finished module of the Python course.
func (a *API) courseTitle(kind, ref string) (title, where string) {
	if a.py == nil {
		return ref, ""
	}
	if l := a.py.lessons[ref]; l != nil {
		return l.Title, fmt.Sprintf("Module %d", a.py.module[l.Module].Number)
	}
	if m := a.py.module[ref]; m != nil {
		name := map[string]string{"exam": "Module exam", "test": "Practical test", "module": "Module finished"}[kind]
		return name + ": " + m.Title, fmt.Sprintf("Module %d", m.Number)
	}
	return ref, ""
}

func (a *API) history(cx context.Context, id string, out *Insights) error {
	rows, err := a.pg.pool.Query(cx, `SELECT reason, ref, amount, at FROM xp_events
		WHERE learner_id = $1 AND reason <> 'exercise' ORDER BY at DESC, id DESC LIMIT 30`, id)
	if err != nil {
		return err
	}
	var reason, ref string
	var h HistoryItem
	_, err = pgx.ForEachRow(rows, []any{&reason, &ref, &h.XP, &h.At}, func() error {
		h.Kind, h.Title = a.eventTitle(reason, ref)
		out.History = append(out.History, h)
		return nil
	})
	return err
}

// eventTitle turns an XP award into words.
func (a *API) eventTitle(reason, ref string) (kind, title string) {
	switch reason {
	case "mission":
		return "goal", "Daily mission"
	case "weekly":
		if strings.HasPrefix(ref, "code:") {
			return "goal", "Weekly coding mission"
		}
		return "goal", "Weekly goal"
	}
	before, rest, _ := strings.Cut(ref, ":")
	switch before {
	case "course":
		what, id, _ := strings.Cut(rest, ":")
		title, _ = a.courseTitle(what, id)
		if what == "quiz" {
			return "lesson", title
		}
		return "exam", title
	case "chest":
		return "goal", "Treasure chest: " + a.practice.categoryTitle(rest)
	case "practice":
		if p := a.projects[rest]; p != nil {
			return "project", p.Title
		}
		if c := a.practice.byID[rest]; c != nil {
			return "challenge", c.Title
		}
		if a.py != nil && a.py.Tasks[rest] != nil {
			return "challenge", a.py.Tasks[rest].Title
		}
	case "code":
		if c := a.challengeByID[rest]; c != nil {
			return "challenge", c.Title
		}
	case "path":
		if l := a.course.lessons[rest]; l != nil {
			return "challenge", l.Title
		}
	default:
		if l := a.course.lessons[ref]; l != nil {
			return "lesson", l.Title
		}
	}
	return "lesson", "Lesson"
}

// recommend picks up to four things to do besides the current step: something
// to repair, another unit that is open, the course module on the same subject,
// and a coding challenge at the right level.
func (a *API) recommend(r *academyRaw, prog *pyProgress, code *PracticeStats, missions []PracticeMission, out *Insights) {
	c := a.course
	if len(out.Weak) > 0 {
		out.Recommend = append(out.Recommend, out.Weak[0])
	}
	current := c.Next(r.done)
	var now *Unit
	if current != "" {
		now = c.units[c.lessons[current].Unit]
	}
	if now != nil && a.py != nil {
		for _, st := range c.Stages {
			for _, t := range st.Topics {
				if t.Unit == now.ID && t.Module != "" && a.py.moduleUnlocked(prog, t.Module) && !prog.row("module", t.Module).passed() {
					m := a.py.module[t.Module]
					out.Recommend = append(out.Recommend, Suggestion{"course", m.Title, "Python course", "/course/m/" + m.ID, "The same subject in more depth"})
				}
			}
		}
	}
	for _, id := range c.Open(r.done) {
		if l := c.lessons[id]; now != nil && l.Unit != now.ID {
			u := c.units[l.Unit]
			out.Recommend = append(out.Recommend, Suggestion{"lesson", u.Title, "Learning path", "/path#" + u.ID, "You've finished everything it needs"})
			break
		}
	}
	// The easiest unsolved challenge about what was learned last.
	for i := len(c.Stages) - 1; i >= 0; i-- {
		done := false
		for _, id := range c.Stages[i].Units {
			done = done || r.done[c.units[id].Lessons[0].ID]
		}
		if !done {
			continue
		}
		var pick *PracticeChallenge
		for _, topic := range c.Stages[i].Practice {
			if slices.ContainsFunc(missions, func(m PracticeMission) bool { return m.ID == topic && m.Locked }) {
				continue
			}
			for _, ch := range a.practice.Challenges {
				if v := code.Statuses[ch.ID]; ch.Category == topic && (v == nil || v.Status != "solved") && (pick == nil || ch.XP < pick.XP) {
					pick = ch
				}
			}
		}
		if pick != nil {
			out.Recommend = append(out.Recommend, Suggestion{"practice", pick.Title, "Practice Missions", "/practice/c/" + pick.ID, "Use what you just learned"})
			break
		}
	}
	out.Recommend = out.Recommend[:min(len(out.Recommend), 4)]
}

func (a *API) getInsights(w http.ResponseWriter, r *http.Request) {
	if !a.practiceReady(w) {
		return
	}
	id, ok := a.practiceLearner(w, r)
	if !ok {
		return
	}
	cx, cancel := ctx()
	defer cancel()
	out, err := a.insights(cx, id, tzParam(r.URL.Query().Get("tz")))
	if err != nil {
		a.fail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, out)
}
