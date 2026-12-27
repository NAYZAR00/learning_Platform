package main

// The Python Programming course: 16 modules of lessons, quizzes, coding
// tasks, exams, practical tests and projects. Content comes from
// data/course/python.json (built and checked by content/course/build.py),
// is copied into PostgreSQL, and is served from there.
//
// Coding tasks are PracticeChallenges, so they run in the same sandbox and
// share the practice submission tables; everything else (quiz and exam
// results, module completion) lives in course_progress and course_attempts.

import (
	"context"
	"crypto/rand"
	"crypto/sha256"
	_ "embed"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	mrand "math/rand/v2"
	"net/http"
	"sort"
	"strings"
	"time"

	"github.com/jackc/pgx/v5"
)

//go:embed data/course/python.json
var pyCourseJSON []byte

const (
	pyPassing       = 80 // percent needed to pass a quiz, exam or practical test
	pyMasteryShare  = 0.8
	XPCourseQuiz    = 10
	XPCourseExam    = 30
	XPCourseTest    = 30
	XPCourseModule  = 50
	pyExamLifetime  = 3 * time.Hour
	pyMaxExamAnswer = 4096
)

type pyModuleLesson struct {
	ID      string `json:"id"`
	Number  int    `json:"number"`
	Title   string `json:"title"`
	Minutes int    `json:"minutes"`
}

type pyModule struct {
	ID      string           `json:"id"`
	Number  int              `json:"number"`
	Title   string           `json:"title"`
	Ready   bool             `json:"ready"`
	Lessons []pyModuleLesson `json:"lessons"`
}

type pyQuestion struct {
	ID          string            `json:"id"`
	Type        string            `json:"type"`
	Prompt      string            `json:"prompt"`
	Code        string            `json:"code,omitempty"`
	Options     []string          `json:"options,omitempty"`
	Answer      int               `json:"answer"`
	Whys        map[string]string `json:"whys,omitempty"`
	Bank        []string          `json:"bank,omitempty"`
	Answers     []string          `json:"answers,omitempty"`
	Lines       []string          `json:"lines,omitempty"`
	Pairs       [][2]string       `json:"pairs"`
	Distractors []string          `json:"distractors,omitempty"`
	Stdin       string            `json:"stdin,omitempty"`
	Explain     string            `json:"explain,omitempty"`
	Topic       string            `json:"topic,omitempty"`
	Lesson      string            `json:"lesson,omitempty"`
}

type pyLesson struct {
	ID          string        `json:"id"`
	Module      string        `json:"module"`
	Number      int           `json:"number"`
	Title       string        `json:"title"`
	TaskIDs     []string      `json:"taskIds"`
	ChallengeID string        `json:"challengeId"`
	Quiz        []*pyQuestion `json:"quiz"`
}

type pyExam struct {
	Size int           `json:"size"`
	Pool []*pyQuestion `json:"pool"`
}

type PyCourse struct {
	Outline  json.RawMessage // the course with every module, served as is
	Modules  []*pyModule
	Lessons  map[string]json.RawMessage
	lessons  map[string]*pyLesson
	Exams    map[string]*pyExam
	Tests    map[string][]string
	Projects map[string]string
	Tasks    map[string]*PracticeChallenge
	module   map[string]*pyModule
}

type pyFile struct {
	Course   json.RawMessage            `json:"course"`
	Lessons  map[string]json.RawMessage `json:"lessons"`
	Exams    map[string]*pyExam         `json:"exams"`
	Tests    map[string][]string        `json:"tests"`
	Projects map[string]string          `json:"projects"`
	Tasks    []*PracticeChallenge       `json:"tasks"`
}

func parsePyCourse(f *pyFile) (*PyCourse, error) {
	pc := &PyCourse{Outline: f.Course, Lessons: f.Lessons, lessons: map[string]*pyLesson{}, Exams: f.Exams,
		Tests: f.Tests, Projects: f.Projects, Tasks: map[string]*PracticeChallenge{}, module: map[string]*pyModule{}}
	var outline struct {
		Modules []*pyModule `json:"modules"`
	}
	if err := json.Unmarshal(f.Course, &outline); err != nil {
		return nil, fmt.Errorf("course outline: %w", err)
	}
	pc.Modules = outline.Modules
	for _, m := range pc.Modules {
		pc.module[m.ID] = m
	}
	for id, raw := range f.Lessons {
		var l pyLesson
		if err := json.Unmarshal(raw, &l); err != nil {
			return nil, fmt.Errorf("lesson %s: %w", id, err)
		}
		if pc.module[l.Module] == nil {
			return nil, fmt.Errorf("lesson %s: unknown module %q", id, l.Module)
		}
		pc.lessons[id] = &l
	}
	for _, t := range f.Tasks {
		if t.Solution == "" || t.TestsCode == "" || t.Module == "" {
			return nil, fmt.Errorf("course task %q is incomplete", t.ID)
		}
		pc.Tasks[t.ID] = t
	}
	if pc.Exams == nil {
		pc.Exams = map[string]*pyExam{}
	}
	return pc, nil
}

func loadPyCourseFile() (*pyFile, error) {
	var f pyFile
	if err := json.Unmarshal(pyCourseJSON, &f); err != nil {
		return nil, fmt.Errorf("data/course/python.json: %w", err)
	}
	return &f, nil
}

// SeedPyCourse copies the course into course_docs: one row per lesson, exam and task.
func (s *PGStore) SeedPyCourse(f *pyFile) error {
	cx, cancel := ctx()
	defer cancel()
	return pgx.BeginFunc(cx, s.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `DELETE FROM course_docs`); err != nil {
			return err
		}
		put := func(id, kind string, pos int, v any) error {
			data, err := json.Marshal(v)
			if err != nil {
				return err
			}
			_, err = tx.Exec(cx, `INSERT INTO course_docs (id, kind, position, data) VALUES ($1, $2, $3, $4)`, id, kind, pos, data)
			return err
		}
		if err := put("python", "course", 0, f.Course); err != nil {
			return err
		}
		ids := make([]string, 0, len(f.Lessons))
		for id := range f.Lessons {
			ids = append(ids, id)
		}
		sort.Strings(ids)
		for i, id := range ids {
			if err := put(id, "lesson", i, f.Lessons[id]); err != nil {
				return err
			}
		}
		for mid, e := range f.Exams {
			if err := put(mid+":exam", "exam", 0, e); err != nil {
				return err
			}
		}
		if err := put("python:tests", "tests", 0, f.Tests); err != nil {
			return err
		}
		if err := put("python:projects", "projects", 0, f.Projects); err != nil {
			return err
		}
		for i, t := range f.Tasks {
			if err := put(t.ID, "task", i, t); err != nil {
				return err
			}
		}
		return nil
	})
}

func (s *PGStore) LoadPyCourse() (*PyCourse, error) {
	cx, cancel := ctx()
	defer cancel()
	rows, err := s.pool.Query(cx, `SELECT id, kind, data FROM course_docs ORDER BY kind, position`)
	if err != nil {
		return nil, err
	}
	f := &pyFile{Lessons: map[string]json.RawMessage{}, Exams: map[string]*pyExam{}}
	var id, kind string
	var data []byte
	if _, err := pgx.ForEachRow(rows, []any{&id, &kind, &data}, func() error {
		raw := json.RawMessage(append([]byte(nil), data...))
		switch kind {
		case "course":
			f.Course = raw
		case "lesson":
			f.Lessons[id] = raw
		case "exam":
			var e pyExam
			if err := json.Unmarshal(raw, &e); err != nil {
				return err
			}
			f.Exams[strings.TrimSuffix(id, ":exam")] = &e
		case "tests":
			return json.Unmarshal(raw, &f.Tests)
		case "projects":
			return json.Unmarshal(raw, &f.Projects)
		case "task":
			var t PracticeChallenge
			if err := json.Unmarshal(raw, &t); err != nil {
				return err
			}
			f.Tasks = append(f.Tasks, &t)
		}
		return nil
	}); err != nil {
		return nil, err
	}
	if f.Course == nil {
		return nil, nil
	}
	return parsePyCourse(f)
}

// loadPyCourse copies the embedded course into PostgreSQL when asked to (or
// when it isn't there yet), then serves it from PostgreSQL.
func loadPyCourse(pg *PGStore, seed bool) (*PyCourse, error) {
	pc, err := pg.LoadPyCourse()
	if err != nil {
		return nil, err
	}
	if seed || pc == nil {
		f, err := loadPyCourseFile()
		if err != nil {
			return nil, err
		}
		if _, err := parsePyCourse(f); err != nil {
			return nil, err
		}
		if err := pg.SeedPyCourse(f); err != nil {
			return nil, fmt.Errorf("seed course: %w", err)
		}
		return pg.LoadPyCourse()
	}
	return pc, nil
}

// ---------- Helpers on the content ----------

func (pc *PyCourse) moduleLessons(mid string) []*pyLesson {
	var out []*pyLesson
	if m := pc.module[mid]; m != nil {
		for _, l := range m.Lessons {
			if pl := pc.lessons[l.ID]; pl != nil {
				out = append(out, pl)
			}
		}
	}
	return out
}

type pyTaskInfo struct {
	Module       string `json:"module"`
	ModuleNumber int    `json:"moduleNumber"`
	ModuleTitle  string `json:"moduleTitle"`
	Lesson       string `json:"lesson,omitempty"`
	LessonNumber int    `json:"lessonNumber,omitempty"`
	LessonTitle  string `json:"lessonTitle,omitempty"`
	Where        string `json:"where"`
	Assessment   string `json:"assessment,omitempty"` // "test" or "project"
}

func (pc *PyCourse) taskInfo(c *PracticeChallenge) pyTaskInfo {
	m := pc.module[c.Module]
	info := pyTaskInfo{Module: c.Module}
	if m != nil {
		info.ModuleNumber, info.ModuleTitle = m.Number, m.Title
	}
	if l := pc.lessons[c.Lesson]; l != nil {
		info.Lesson, info.LessonNumber, info.LessonTitle = l.ID, l.Number, l.Title
		info.Where = fmt.Sprintf("Lesson %d.%d: %s", info.ModuleNumber, l.Number, l.Title)
		return info
	}
	if c.Kind == "test" {
		info.Assessment, info.Where = "test", fmt.Sprintf("Module %d practical test", info.ModuleNumber)
	} else {
		info.Assessment, info.Where = "project", fmt.Sprintf("Module %d project", info.ModuleNumber)
	}
	return info
}

// siblings are the tasks shown next to this one: its lesson's, or the module test's.
func (pc *PyCourse) siblings(c *PracticeChallenge) []PracticeChallenge {
	var ids []string
	if l := pc.lessons[c.Lesson]; l != nil {
		ids = append(append(ids, l.TaskIDs...), l.ChallengeID)
	} else if c.Kind == "test" {
		ids = pc.Tests[c.Module]
	} else {
		ids = []string{c.ID}
	}
	out := make([]PracticeChallenge, 0, len(ids))
	for _, id := range ids {
		if t := pc.Tasks[id]; t != nil {
			card := t.Card()
			card.LevelLabel = t.LevelLabel
			out = append(out, card)
		}
	}
	return out
}

// ---------- A learner's progress ----------

type pyRow struct {
	Best     float64    `json:"best"`
	Attempts int        `json:"attempts"`
	PassedAt *time.Time `json:"passedAt,omitempty"`
}

func (r *pyRow) passed() bool { return r != nil && r.PassedAt != nil }

type pyProgress struct {
	rows     map[string]map[string]*pyRow // kind -> ref -> row
	solved   map[string]bool              // course task id -> solved
	tried    map[string]bool
	testBest map[string]float64 // test task id -> best share of tests passed
	nickname string
	hearts   int
	heartsAt time.Time
}

func loadPyProgress(cx context.Context, q querier, id string) (*pyProgress, error) {
	p := &pyProgress{rows: map[string]map[string]*pyRow{}, solved: map[string]bool{}, tried: map[string]bool{}, testBest: map[string]float64{},
		hearts: MaxHearts, heartsAt: time.Now()}
	err := q.QueryRow(cx, `SELECT nickname, hearts, hearts_at FROM learners WHERE id = $1`, id).Scan(&p.nickname, &p.hearts, &p.heartsAt)
	if errors.Is(err, pgx.ErrNoRows) {
		return p, nil
	}
	if err != nil {
		return nil, err
	}
	rows, err := q.Query(cx, `SELECT kind, ref, best, attempts, passed_at FROM course_progress WHERE learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	var kind, ref string
	var row pyRow
	if _, err := pgx.ForEachRow(rows, []any{&kind, &ref, &row.Best, &row.Attempts, &row.PassedAt}, func() error {
		if p.rows[kind] == nil {
			p.rows[kind] = map[string]*pyRow{}
		}
		v := row
		p.rows[kind][ref] = &v
		return nil
	}); err != nil {
		return nil, err
	}
	rows, err = q.Query(cx, `SELECT challenge_id, solved_at IS NOT NULL FROM practice_progress WHERE learner_id = $1 AND category = 'course'`, id)
	if err != nil {
		return nil, err
	}
	var cid string
	var solved bool
	if _, err := pgx.ForEachRow(rows, []any{&cid, &solved}, func() error {
		p.solved[cid] = solved
		return nil
	}); err != nil {
		return nil, err
	}
	rows, err = q.Query(cx, `SELECT challenge_id, max(passed::float8 / total) FROM practice_submissions
		WHERE learner_id = $1 AND mode = 'submit' AND total > 0 AND challenge_id LIKE 'py-m%' GROUP BY challenge_id`, id)
	if err != nil {
		return nil, err
	}
	var share float64
	if _, err := pgx.ForEachRow(rows, []any{&cid, &share}, func() error {
		p.tried[cid] = true
		p.testBest[cid] = share
		return nil
	}); err != nil {
		return nil, err
	}
	return p, nil
}

func (p *pyProgress) row(kind, ref string) *pyRow { return p.rows[kind][ref] }

func (pc *PyCourse) moduleUnlocked(p *pyProgress, mid string) bool {
	m := pc.module[mid]
	if m == nil || !m.Ready {
		return false
	}
	if m.Number == 1 {
		return true
	}
	for _, o := range pc.Modules {
		if o.Number == m.Number-1 {
			return p.row("module", o.ID).passed()
		}
	}
	return false
}

func (pc *PyCourse) lessonUnlocked(p *pyProgress, lid string) bool {
	l := pc.lessons[lid]
	if l == nil || !pc.moduleUnlocked(p, l.Module) {
		return false
	}
	for _, o := range pc.moduleLessons(l.Module) {
		if o.Number == l.Number-1 {
			return p.row("quiz", o.ID).passed()
		}
	}
	return l.Number == 1
}

func (pc *PyCourse) assessmentsUnlocked(p *pyProgress, mid string) bool {
	ls := pc.moduleLessons(mid)
	if len(ls) == 0 || !pc.moduleUnlocked(p, mid) {
		return false
	}
	for _, l := range ls {
		if !p.row("quiz", l.ID).passed() {
			return false
		}
	}
	return true
}

// testScore is the average best share of tests passed over the practical test's tasks.
func (pc *PyCourse) testScore(p *pyProgress, mid string) float64 {
	ids := pc.Tests[mid]
	if len(ids) == 0 {
		return 0
	}
	sum := 0.0
	for _, id := range ids {
		sum += p.testBest[id]
	}
	return sum / float64(len(ids))
}

type pyLessonState struct {
	Unlocked   bool   `json:"unlocked"`
	Quiz       *pyRow `json:"quiz,omitempty"`
	QuizPassed bool   `json:"quizPassed"`
	Solved     int    `json:"solved"`
	Tasks      int    `json:"tasks"`
	Challenge  bool   `json:"challenge"`
	Practical  bool   `json:"practical"` // 80% of the exercises solved
	Mastered   bool   `json:"mastered"`  // quiz, practical and challenge all done
}

type pyModuleState struct {
	Unlocked      bool       `json:"unlocked"`
	LessonsPassed int        `json:"lessonsPassed"`
	Lessons       int        `json:"lessons"`
	Assessments   bool       `json:"assessments"`
	Exam          *pyRow     `json:"exam,omitempty"`
	ExamPassed    bool       `json:"examPassed"`
	TestScore     float64    `json:"testScore"`
	TestPassed    bool       `json:"testPassed"`
	ProjectSolved bool       `json:"projectSolved"`
	Completed     bool       `json:"completed"`
	CompletedAt   *time.Time `json:"completedAt,omitempty"`
}

func (pc *PyCourse) lessonState(p *pyProgress, l *pyLesson) pyLessonState {
	st := pyLessonState{Unlocked: pc.lessonUnlocked(p, l.ID), Quiz: p.row("quiz", l.ID), Tasks: len(l.TaskIDs), Challenge: p.solved[l.ChallengeID]}
	st.QuizPassed = st.Quiz.passed()
	for _, id := range l.TaskIDs {
		if p.solved[id] {
			st.Solved++
		}
	}
	st.Practical = st.Tasks > 0 && float64(st.Solved) >= pyMasteryShare*float64(st.Tasks)
	st.Mastered = st.QuizPassed && st.Practical && st.Challenge
	return st
}

func (pc *PyCourse) moduleState(p *pyProgress, m *pyModule) pyModuleState {
	st := pyModuleState{Unlocked: pc.moduleUnlocked(p, m.ID), Lessons: len(m.Lessons), Exam: p.row("exam", m.ID)}
	for _, l := range m.Lessons {
		if p.row("quiz", l.ID).passed() {
			st.LessonsPassed++
		}
	}
	st.Assessments = pc.assessmentsUnlocked(p, m.ID)
	st.ExamPassed = st.Exam.passed()
	st.TestScore = pc.testScore(p, m.ID)
	st.TestPassed = p.row("test", m.ID).passed()
	st.ProjectSolved = p.solved[pc.Projects[m.ID]]
	done := p.row("module", m.ID)
	st.Completed = done.passed()
	if st.Completed {
		st.CompletedAt = done.PassedAt
	}
	return st
}

// ---------- Recording results ----------

func upsertPyRow(cx context.Context, tx pgx.Tx, id, kind, ref string, score float64, passed bool) (firstPass bool, err error) {
	var before *time.Time
	err = tx.QueryRow(cx, `SELECT passed_at FROM course_progress WHERE learner_id = $1 AND kind = $2 AND ref = $3`, id, kind, ref).Scan(&before)
	if err != nil && !errors.Is(err, pgx.ErrNoRows) {
		return false, err
	}
	_, err = tx.Exec(cx, `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at)
		VALUES ($1, $2, $3, $4, 1, CASE WHEN $5 THEN now() END)
		ON CONFLICT (learner_id, kind, ref) DO UPDATE SET best = greatest(course_progress.best, EXCLUDED.best),
			attempts = course_progress.attempts + 1, passed_at = coalesce(course_progress.passed_at, EXCLUDED.passed_at), updated_at = now()`,
		id, kind, ref, score, passed)
	return passed && before == nil, err
}

func insertPyAttempt(cx context.Context, tx pgx.Tx, id, kind, ref string, score float64, passed bool, detail any) error {
	data, err := json.Marshal(detail)
	if err != nil {
		return err
	}
	_, err = tx.Exec(cx, `INSERT INTO course_attempts (learner_id, kind, ref, score, passed, detail) VALUES ($1, $2, $3, $4, $5, $6)`,
		id, kind, ref, score, passed, data)
	return err
}

func pyXP(cx context.Context, tx pgx.Tx, id string, amount int, reason, ref string, today Day) error {
	if amount <= 0 {
		return nil
	}
	_, err := tx.Exec(cx, `INSERT INTO xp_events (learner_id, amount, reason, ref, day) VALUES ($1, $2, $3, $4, $5) ON CONFLICT DO NOTHING`,
		id, amount, reason, ref, dayT(today))
	return err
}

type pyCourseNews struct {
	TestPassed      bool   `json:"testPassed,omitempty"`
	ModuleCompleted bool   `json:"moduleCompleted,omitempty"`
	Module          string `json:"module"`
}

// pyFinishModule records the practical test and the whole module once they're done.
func (pc *PyCourse) pyFinishModule(cx context.Context, tx pgx.Tx, id, mid string, today Day) (pyCourseNews, error) {
	news := pyCourseNews{Module: mid}
	p, err := loadPyProgress(cx, tx, id)
	if err != nil {
		return news, err
	}
	if !pc.assessmentsUnlocked(p, mid) {
		return news, nil
	}
	if score := pc.testScore(p, mid); score*100 >= pyPassing && !p.row("test", mid).passed() {
		first, err := upsertPyRow(cx, tx, id, "test", mid, score*100, true)
		if err != nil {
			return news, err
		}
		if first {
			news.TestPassed = true
			if err := pyXP(cx, tx, id, XPCourseTest, "course", "course:test:"+mid, today); err != nil {
				return news, err
			}
		}
		p.rows["test"] = map[string]*pyRow{mid: {PassedAt: &time.Time{}}}
	}
	if p.row("exam", mid).passed() && p.row("test", mid).passed() && p.solved[pc.Projects[mid]] && !p.row("module", mid).passed() {
		first, err := upsertPyRow(cx, tx, id, "module", mid, 100, true)
		if err != nil {
			return news, err
		}
		if first {
			news.ModuleCompleted = true
			if err := pyXP(cx, tx, id, XPCourseModule, "course", "course:module:"+mid, today); err != nil {
				return news, err
			}
		}
	}
	return news, nil
}

type pyAfterTask struct {
	activityResult
	Course pyCourseNews `json:"course"`
}

// PyAfterTask runs after a course task is solved: it may pass the practical test or finish the module.
func (s *PGStore) PyAfterTask(c *Course, pc *PyCourse, id, mid string, loc *time.Location) (*pyAfterTask, error) {
	var news pyCourseNews
	out, err := s.activity(c, id, loc, func(cx context.Context, tx pgx.Tx, _ *academyRaw, today Day) error {
		var err error
		news, err = pc.pyFinishModule(cx, tx, id, mid, today)
		return err
	})
	if err != nil {
		return nil, err
	}
	return &pyAfterTask{*out, news}, nil
}

type pyQuizResult struct {
	activityResult
	Passed    bool            `json:"passed"`
	FirstPass bool            `json:"firstPass"`
	Score     int             `json:"score"`
	Weak      []pyWeak        `json:"weak"`
	Next      *pyModuleLesson `json:"next,omitempty"`
}

type pyWeak struct {
	Topic string `json:"topic"`
	Count int    `json:"count"`
}

// PyQuiz records a finished lesson quiz. The first pass gives lesson XP plus
// XP for each question right first time, and unlocks the next lesson.
func (s *PGStore) PyQuiz(c *Course, pc *PyCourse, id, lid string, correct, total int, wrong []string, loc *time.Location) (*pyQuizResult, error) {
	l := pc.lessons[lid]
	if l == nil {
		return nil, ErrNotFound
	}
	res := &pyQuizResult{Weak: []pyWeak{}}
	if total > 0 {
		res.Score = correct * 100 / total
	}
	res.Passed = res.Score >= pyPassing
	out, err := s.activity(c, id, loc, func(cx context.Context, tx pgx.Tx, r *academyRaw, today Day) error {
		p, err := loadPyProgress(cx, tx, id)
		if err != nil {
			return err
		}
		if !pc.lessonUnlocked(p, lid) {
			return ErrLocked
		}
		practice := p.row("quiz", lid).passed()
		if practice { // practising a passed quiz wins a heart back
			n, clock, _ := HeartsNow(r.hearts, r.heartsAt, time.Now())
			if n < MaxHearts {
				if _, err := tx.Exec(cx, `UPDATE learners SET hearts = $2, hearts_at = $3 WHERE id = $1`, id, n+1, clock); err != nil {
					return err
				}
			}
		}
		if res.FirstPass, err = upsertPyRow(cx, tx, id, "quiz", lid, float64(res.Score), res.Passed); err != nil {
			return err
		}
		if err := insertPyAttempt(cx, tx, id, "quiz", lid, float64(res.Score), res.Passed, map[string]any{"correct": correct, "total": total, "wrong": wrong}); err != nil {
			return err
		}
		if res.FirstPass {
			if err := pyXP(cx, tx, id, XPCourseQuiz, "lesson", "course:quiz:"+lid, today); err != nil {
				return err
			}
			if err := pyXP(cx, tx, id, correct*XPExercise, "exercise", "course:quiz:"+lid, today); err != nil {
				return err
			}
		}
		return nil
	})
	if err != nil {
		return nil, err
	}
	res.activityResult = *out
	counts := map[string]int{}
	byID := map[string]*pyQuestion{}
	for _, q := range l.Quiz {
		byID[q.ID] = q
	}
	for _, w := range wrong {
		if q := byID[w]; q != nil && q.Topic != "" {
			counts[q.Topic]++
		}
	}
	for t, n := range counts {
		res.Weak = append(res.Weak, pyWeak{t, n})
	}
	sort.Slice(res.Weak, func(i, j int) bool {
		return res.Weak[i].Count > res.Weak[j].Count || (res.Weak[i].Count == res.Weak[j].Count && res.Weak[i].Topic < res.Weak[j].Topic)
	})
	if res.Passed {
		for _, o := range pc.moduleLessons(l.Module) {
			if o.Number == l.Number+1 {
				for _, ml := range pc.module[l.Module].Lessons {
					if ml.ID == o.ID {
						v := ml
						res.Next = &v
					}
				}
			}
		}
	}
	return res, nil
}

// PyLoseHeart takes a heart for a wrong quiz answer, unless the quiz was already passed.
func (s *PGStore) PyLoseHeart(pc *PyCourse, id, lid string) (Hearts, error) {
	if pc.lessons[lid] == nil {
		return Hearts{}, ErrNotFound
	}
	cx, cancel := ctx()
	defer cancel()
	var out Hearts
	err := pgx.BeginFunc(cx, s.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `INSERT INTO learners (id) VALUES ($1) ON CONFLICT (id) DO NOTHING`, id); err != nil {
			return err
		}
		var stored int
		var at time.Time
		if err := tx.QueryRow(cx, `SELECT hearts, hearts_at FROM learners WHERE id = $1 FOR UPDATE`, id).Scan(&stored, &at); err != nil {
			return err
		}
		var passed bool
		if err := tx.QueryRow(cx, `SELECT EXISTS (SELECT 1 FROM course_progress WHERE learner_id = $1 AND kind = 'quiz' AND ref = $2 AND passed_at IS NOT NULL)`,
			id, lid).Scan(&passed); err != nil {
			return err
		}
		now := time.Now()
		n, clock, view := HeartsNow(stored, at, now)
		if passed {
			out = view
			return nil
		}
		if n == 0 {
			out = view
			return ErrNoHearts
		}
		if n == MaxHearts {
			clock = now
		}
		if _, err := tx.Exec(cx, `UPDATE learners SET hearts = $2, hearts_at = $3 WHERE id = $1`, id, n-1, clock); err != nil {
			return err
		}
		_, _, out = HeartsNow(n-1, clock, now)
		return nil
	})
	return out, err
}

// ---------- Module exams ----------

// pyExamQuestion is what a learner sees: no answers, arrange lines and match columns shuffled.
type pyExamQuestion struct {
	ID      string   `json:"id"`
	Type    string   `json:"type"`
	Prompt  string   `json:"prompt"`
	Code    string   `json:"code,omitempty"`
	Options []string `json:"options,omitempty"`
	Bank    []string `json:"bank,omitempty"`
	Answers []string `json:"answers,omitempty"` // one empty string per gap
	Lines   []string `json:"lines,omitempty"`
	Left    []string `json:"left,omitempty"`  // match: the left column, in pair order
	Right   []string `json:"right,omitempty"` // match: the right column, shuffled
	Stdin   string   `json:"stdin,omitempty"` // what the user types, for output questions about input()
}

type pyExamSession struct {
	Questions []string         `json:"questions"`
	Order     map[string][]int `json:"order"` // arrange, match: shown line (or right item) i is original Order[i]
}

func newSessionID() string {
	b := make([]byte, 16)
	_, _ = rand.Read(b)
	return hex.EncodeToString(b)
}

// pickExam draws `size` questions spread over the lessons: two each first, then the rest at random.
func pickExam(e *pyExam, rng *mrand.Rand) []*pyQuestion {
	byLesson := map[string][]*pyQuestion{}
	var lessons []string
	for _, q := range e.Pool {
		if byLesson[q.Lesson] == nil {
			lessons = append(lessons, q.Lesson)
		}
		byLesson[q.Lesson] = append(byLesson[q.Lesson], q)
	}
	sort.Strings(lessons)
	per := e.Size / max(len(lessons), 1)
	per = min(per, 2)
	var picked, rest []*pyQuestion
	for _, l := range lessons {
		qs := append([]*pyQuestion(nil), byLesson[l]...)
		rng.Shuffle(len(qs), func(i, j int) { qs[i], qs[j] = qs[j], qs[i] })
		n := min(per, len(qs))
		picked = append(picked, qs[:n]...)
		rest = append(rest, qs[n:]...)
	}
	rng.Shuffle(len(rest), func(i, j int) { rest[i], rest[j] = rest[j], rest[i] })
	for len(picked) < e.Size && len(rest) > 0 {
		picked, rest = append(picked, rest[0]), rest[1:]
	}
	rng.Shuffle(len(picked), func(i, j int) { picked[i], picked[j] = picked[j], picked[i] })
	return picked
}

// showExamQuestion strips the answer from a question. order is set when the page gets shuffled pieces.
func showExamQuestion(q *pyQuestion, rng *mrand.Rand) (v pyExamQuestion, order []int) {
	v = pyExamQuestion{ID: q.ID, Type: q.Type, Prompt: q.Prompt, Code: q.Code, Options: q.Options, Bank: q.Bank, Stdin: q.Stdin}
	switch q.Type {
	case "blanks":
		v.Answers = make([]string, len(q.Answers))
	case "arrange":
		pieces := append(append([]string(nil), q.Lines...), q.Distractors...)
		order = rng.Perm(len(pieces))
		for _, o := range order {
			v.Lines = append(v.Lines, pieces[o])
		}
	case "match":
		order = rng.Perm(len(q.Pairs))
		for i, o := range order {
			v.Left = append(v.Left, q.Pairs[i][0])
			v.Right = append(v.Right, q.Pairs[o][1])
		}
	}
	return v, order
}

func (s *PGStore) PyExamStart(pc *PyCourse, id, mid string) (string, []pyExamQuestion, error) {
	e := pc.Exams[mid]
	if e == nil {
		return "", nil, ErrNotFound
	}
	cx, cancel := ctx()
	defer cancel()
	p, err := loadPyProgress(cx, s.pool, id)
	if err != nil {
		return "", nil, err
	}
	if !pc.assessmentsUnlocked(p, mid) {
		return "", nil, ErrLocked
	}
	rng := mrand.New(mrand.NewPCG(mrand.Uint64(), mrand.Uint64()))
	qs := pickExam(e, rng)
	sess := pyExamSession{Order: map[string][]int{}}
	out := make([]pyExamQuestion, len(qs))
	for i, q := range qs {
		sess.Questions = append(sess.Questions, q.ID)
		v, order := showExamQuestion(q, rng)
		if order != nil {
			sess.Order[q.ID] = order
		}
		out[i] = v
	}
	sid := newSessionID()
	data, _ := json.Marshal(sess)
	if _, err := s.pool.Exec(cx, `INSERT INTO course_exam_sessions (id, learner_id, module, questions) VALUES ($1, $2, $3, $4)`, sid, id, mid, data); err != nil {
		return "", nil, err
	}
	return sid, out, nil
}

type pyExamItem struct {
	ID          string `json:"id"`
	Lesson      string `json:"lesson"`
	LessonTitle string `json:"lessonTitle"`
	Topic       string `json:"topic"`
	Type        string `json:"type"`
	Prompt      string `json:"prompt"`
	Code        string `json:"code,omitempty"`
	Stdin       string `json:"stdin,omitempty"`
	OK          bool   `json:"ok"`
	Given       string `json:"given"`
	Right       string `json:"right"`
	Explain     string `json:"explain"`
	Why         string `json:"why,omitempty"` // why the chosen option is wrong
}

type pyExamWeak struct {
	Lesson string   `json:"lesson"`
	Title  string   `json:"title"`
	Wrong  int      `json:"wrong"`
	Total  int      `json:"total"`
	Topics []string `json:"topics"`
}

type pyExamResult struct {
	activityResult
	Score     int          `json:"score"`
	Correct   int          `json:"correct"`
	Total     int          `json:"total"`
	Passed    bool         `json:"passed"`
	FirstPass bool         `json:"firstPass"`
	Items     []pyExamItem `json:"items"`
	Weak      []pyExamWeak `json:"weak"`
	Course    pyCourseNews `json:"course"`
}

// gradeExamAnswer checks one answer. order maps shown arrange lines and match items back to the originals.
func gradeExamAnswer(q *pyQuestion, raw json.RawMessage, order []int) (ok bool, given, right, why string) {
	switch q.Type {
	case "choice", "output", "error":
		right = ""
		if q.Type == "error" {
			lines := strings.Split(q.Code, "\n")
			right = fmt.Sprintf("Line %d: %s", q.Answer+1, strings.TrimSpace(lines[q.Answer]))
		} else {
			right = q.Options[q.Answer]
		}
		var v *int
		if json.Unmarshal(raw, &v) != nil || v == nil {
			return false, "(no answer)", right, ""
		}
		if q.Type == "error" {
			lines := strings.Split(q.Code, "\n")
			if *v >= 0 && *v < len(lines) {
				given = fmt.Sprintf("Line %d: %s", *v+1, strings.TrimSpace(lines[*v]))
			}
		} else if *v >= 0 && *v < len(q.Options) {
			given = q.Options[*v]
			why = q.Whys[fmt.Sprint(*v)]
		}
		return *v == q.Answer, given, right, why
	case "blanks":
		right = strings.Join(q.Answers, ", ")
		var v []*int
		if json.Unmarshal(raw, &v) != nil || len(v) != len(q.Answers) {
			return false, "(no answer)", right, ""
		}
		words := make([]string, len(v))
		ok = true
		for i, b := range v {
			if b == nil || *b < 0 || *b >= len(q.Bank) {
				ok, words[i] = false, "?"
				continue
			}
			words[i] = q.Bank[*b]
			ok = ok && words[i] == q.Answers[i]
		}
		return ok, strings.Join(words, ", "), right, ""
	case "arrange":
		right = strings.Join(q.Lines, "\n")
		pieces := append(append([]string(nil), q.Lines...), q.Distractors...)
		var v []int
		if json.Unmarshal(raw, &v) != nil || len(v) == 0 {
			return false, "(no answer)", right, ""
		}
		chosen := make([]string, 0, len(v))
		for _, i := range v {
			if i < 0 || i >= len(order) {
				return false, "(invalid answer)", right, ""
			}
			chosen = append(chosen, pieces[order[i]])
		}
		given = strings.Join(chosen, "\n")
		return given == right, given, right, ""
	case "match": // the answer is, for each left item, the shown right item; pairs are reported as "left<tab>right" lines
		var v []*int
		answered := json.Unmarshal(raw, &v) == nil && len(v) == len(q.Pairs) && len(order) == len(q.Pairs)
		want, got := make([]string, len(q.Pairs)), make([]string, len(q.Pairs))
		ok = answered
		for i, p := range q.Pairs {
			want[i] = p[0] + "\t" + p[1]
			pick := "?"
			if answered && v[i] != nil && *v[i] >= 0 && *v[i] < len(order) {
				pick = q.Pairs[order[*v[i]]][1]
			}
			got[i] = p[0] + "\t" + pick
			ok = ok && got[i] == want[i]
		}
		right = strings.Join(want, "\n")
		if !answered {
			return false, "(no answer)", right, ""
		}
		return ok, strings.Join(got, "\n"), right, ""
	}
	return false, "", "", ""
}

func (s *PGStore) PyExamSubmit(c *Course, pc *PyCourse, id, mid, sid string, answers map[string]json.RawMessage, loc *time.Location) (*pyExamResult, error) {
	e := pc.Exams[mid]
	if e == nil {
		return nil, ErrNotFound
	}
	byID := map[string]*pyQuestion{}
	for _, q := range e.Pool {
		byID[q.ID] = q
	}
	res := &pyExamResult{Items: []pyExamItem{}, Weak: []pyExamWeak{}}
	out, err := s.activity(c, id, loc, func(cx context.Context, tx pgx.Tx, _ *academyRaw, today Day) error {
		var data []byte
		var created time.Time
		var submitted *time.Time
		err := tx.QueryRow(cx, `SELECT questions, created_at, submitted_at FROM course_exam_sessions
			WHERE id = $1 AND learner_id = $2 AND module = $3 FOR UPDATE`, sid, id, mid).Scan(&data, &created, &submitted)
		if errors.Is(err, pgx.ErrNoRows) {
			return ErrNotFound
		}
		if err != nil {
			return err
		}
		if submitted != nil {
			return errPyExamUsed
		}
		if time.Since(created) > pyExamLifetime {
			return errPyExamExpired
		}
		var sess pyExamSession
		if err := json.Unmarshal(data, &sess); err != nil {
			return err
		}
		perLesson := map[string]*pyExamWeak{}
		for _, qid := range sess.Questions {
			q := byID[qid]
			if q == nil {
				continue
			}
			ok, given, right, why := gradeExamAnswer(q, answers[qid], sess.Order[qid])
			title := ""
			if l := pc.lessons[q.Lesson]; l != nil {
				title = l.Title
			}
			it := pyExamItem{ID: q.ID, Lesson: q.Lesson, LessonTitle: title, Topic: q.Topic, Type: q.Type, Prompt: q.Prompt, Code: q.Code, Stdin: q.Stdin,
				OK: ok, Given: given, Right: right, Explain: q.Explain, Why: why}
			res.Items = append(res.Items, it)
			w := perLesson[q.Lesson]
			if w == nil {
				w = &pyExamWeak{Lesson: q.Lesson, Title: title, Topics: []string{}}
				perLesson[q.Lesson] = w
			}
			w.Total++
			if ok {
				res.Correct++
			} else {
				w.Wrong++
				if q.Topic != "" && !contains(w.Topics, q.Topic) {
					w.Topics = append(w.Topics, q.Topic)
				}
			}
		}
		res.Total = len(res.Items)
		if res.Total > 0 {
			res.Score = res.Correct * 100 / res.Total
		}
		res.Passed = res.Score >= pyPassing
		for _, w := range perLesson {
			if w.Wrong > 0 && float64(w.Total-w.Wrong) < pyMasteryShare*float64(w.Total) {
				res.Weak = append(res.Weak, *w)
			}
		}
		sort.Slice(res.Weak, func(i, j int) bool { return res.Weak[i].Lesson < res.Weak[j].Lesson })
		if _, err := tx.Exec(cx, `UPDATE course_exam_sessions SET submitted_at = now() WHERE id = $1`, sid); err != nil {
			return err
		}
		if res.FirstPass, err = upsertPyRow(cx, tx, id, "exam", mid, float64(res.Score), res.Passed); err != nil {
			return err
		}
		if err := insertPyAttempt(cx, tx, id, "exam", mid, float64(res.Score), res.Passed, map[string]any{"items": res.Items, "weak": res.Weak}); err != nil {
			return err
		}
		if res.FirstPass {
			if err := pyXP(cx, tx, id, XPCourseExam, "course", "course:exam:"+mid, today); err != nil {
				return err
			}
		}
		res.Course, err = pc.pyFinishModule(cx, tx, id, mid, today)
		return err
	})
	if err != nil {
		return nil, err
	}
	res.activityResult = *out
	return res, nil
}

var (
	errPyExamUsed    = errors.New("this exam attempt was already submitted")
	errPyExamExpired = errors.New("this exam attempt has expired; start a new one")
)

func contains(list []string, s string) bool {
	for _, v := range list {
		if v == s {
			return true
		}
	}
	return false
}

type pyAttempt struct {
	Score  float64   `json:"score"`
	Passed bool      `json:"passed"`
	At     time.Time `json:"at"`
}

func (s *PGStore) pyAttempts(cx context.Context, id, kind, ref string, limit int) ([]pyAttempt, error) {
	rows, err := s.pool.Query(cx, `SELECT score, passed, at FROM course_attempts WHERE learner_id = $1 AND kind = $2 AND ref = $3
		ORDER BY at DESC, id DESC LIMIT $4`, id, kind, ref, limit)
	if err != nil {
		return nil, err
	}
	out := []pyAttempt{}
	var a pyAttempt
	_, err = pgx.ForEachRow(rows, []any{&a.Score, &a.Passed, &a.At}, func() error { out = append(out, a); return nil })
	return out, err
}

// ---------- HTTP ----------

func (a *API) pyRoutes(mux *http.ServeMux) {
	mux.HandleFunc("GET /api/course", a.pyCourseView)
	mux.HandleFunc("GET /api/course/modules/{mid}", a.pyModuleView)
	mux.HandleFunc("GET /api/course/modules/{mid}/certificate", a.pyCertificate)
	mux.HandleFunc("POST /api/course/modules/{mid}/exam", a.pyExamStartH)
	mux.HandleFunc("POST /api/course/modules/{mid}/exam/submit", a.pyExamSubmitH)
	mux.HandleFunc("GET /api/course/lessons/{lid}", a.pyLessonView)
	mux.HandleFunc("POST /api/course/lessons/{lid}/quiz", a.pyQuizH)
	mux.HandleFunc("POST /api/course/lessons/{lid}/wrong", a.pyWrongH)
}

func (a *API) pyReady(w http.ResponseWriter) bool {
	if !a.academyReady(w) {
		return false
	}
	if a.py == nil {
		writeErr(w, http.StatusServiceUnavailable, "the Python course isn't loaded on this server")
		return false
	}
	return true
}

func (a *API) pyFail(w http.ResponseWriter, err error) {
	switch {
	case errors.Is(err, ErrNotFound):
		writeErr(w, http.StatusNotFound, "not found")
	case errors.Is(err, ErrLocked):
		writeErr(w, http.StatusForbidden, "this part of the course is still locked")
	case errors.Is(err, ErrNoHearts):
		writeErr(w, http.StatusConflict, "out of hearts")
	case errors.Is(err, errPyExamUsed), errors.Is(err, errPyExamExpired):
		writeErr(w, http.StatusConflict, err.Error())
	default:
		a.fail(w, err)
	}
}

// pyTaskAllowed refuses course tasks the learner hasn't unlocked yet.
func (a *API) pyTaskAllowed(w http.ResponseWriter, id string, c *PracticeChallenge) bool {
	cx, cancel := ctx()
	defer cancel()
	p, err := loadPyProgress(cx, a.pg.pool, id)
	if err != nil {
		a.fail(w, err)
		return false
	}
	ok := false
	if c.Lesson != "" {
		ok = a.py.lessonUnlocked(p, c.Lesson)
	} else {
		ok = a.py.assessmentsUnlocked(p, c.Module)
	}
	if !ok {
		writeErr(w, http.StatusForbidden, "this task is still locked: finish the lessons before it first")
	}
	return ok
}

func (a *API) pyLoad(w http.ResponseWriter, r *http.Request) (string, *pyProgress, bool) {
	if !a.pyReady(w) {
		return "", nil, false
	}
	id, ok := a.practiceLearner(w, r)
	if !ok {
		return "", nil, false
	}
	cx, cancel := ctx()
	defer cancel()
	p, err := loadPyProgress(cx, a.pg.pool, id)
	if err != nil {
		a.fail(w, err)
		return "", nil, false
	}
	return id, p, true
}

func (a *API) pyCourseView(w http.ResponseWriter, r *http.Request) {
	_, p, ok := a.pyLoad(w, r)
	if !ok {
		return
	}
	modules := map[string]pyModuleState{}
	lessons := map[string]pyLessonState{}
	for _, m := range a.py.Modules {
		modules[m.ID] = a.py.moduleState(p, m)
		for _, l := range a.py.moduleLessons(m.ID) {
			lessons[l.ID] = a.py.lessonState(p, l)
		}
	}
	writeJSON(w, http.StatusOK, map[string]any{"course": a.py.Outline, "modules": modules, "lessons": lessons, "runner": a.runner != nil})
}

type pyTaskCard struct {
	PracticeChallenge
	Status string  `json:"status"` // "", "attempted" or "solved"
	Best   float64 `json:"best"`   // best share of tests passed
}

func (a *API) pyCards(p *pyProgress, ids []string) []pyTaskCard {
	out := make([]pyTaskCard, 0, len(ids))
	for _, id := range ids {
		t := a.py.Tasks[id]
		if t == nil {
			continue
		}
		card := t.Card()
		card.LevelLabel = t.LevelLabel
		st := ""
		if p.solved[id] {
			st = "solved"
		} else if p.tried[id] {
			st = "attempted"
		}
		out = append(out, pyTaskCard{card, st, p.testBest[id]})
	}
	return out
}

func (a *API) pyLessonView(w http.ResponseWriter, r *http.Request) {
	id, p, ok := a.pyLoad(w, r)
	if !ok {
		return
	}
	l := a.py.lessons[r.PathValue("lid")]
	if l == nil {
		writeErr(w, http.StatusNotFound, "no such lesson")
		return
	}
	st := a.py.lessonState(p, l)
	if !st.Unlocked {
		writeErr(w, http.StatusForbidden, "this lesson is still locked: pass the previous lesson's quiz first")
		return
	}
	m := a.py.module[l.Module]
	var prev, next *pyModuleLesson
	for i, o := range m.Lessons {
		if o.ID == l.ID {
			if i > 0 {
				prev = &m.Lessons[i-1]
			}
			if i+1 < len(m.Lessons) {
				next = &m.Lessons[i+1]
			}
		}
	}
	_, _, hearts := HeartsNow(p.hearts, p.heartsAt, time.Now())
	_ = id
	writeJSON(w, http.StatusOK, map[string]any{
		"lesson": a.py.Lessons[l.ID], "module": map[string]any{"id": m.ID, "number": m.Number, "title": m.Title, "lessons": len(m.Lessons)},
		"state": st, "tasks": a.pyCards(p, l.TaskIDs), "challenge": a.pyCards(p, []string{l.ChallengeID}),
		"prev": prev, "next": next, "nextUnlocked": next != nil && a.py.lessonUnlocked(p, next.ID),
		"hearts": hearts, "runner": a.runner != nil,
	})
}

func (a *API) pyModuleView(w http.ResponseWriter, r *http.Request) {
	id, p, ok := a.pyLoad(w, r)
	if !ok {
		return
	}
	m := a.py.module[r.PathValue("mid")]
	if m == nil {
		writeErr(w, http.StatusNotFound, "no such module")
		return
	}
	lessons := map[string]pyLessonState{}
	for _, l := range a.py.moduleLessons(m.ID) {
		lessons[l.ID] = a.py.lessonState(p, l)
	}
	cx, cancel := ctx()
	defer cancel()
	attempts, err := a.pg.pyAttempts(cx, id, "exam", m.ID, 10)
	if err != nil {
		a.fail(w, err)
		return
	}
	var exam map[string]any
	if e := a.py.Exams[m.ID]; e != nil {
		exam = map[string]any{"size": e.Size, "pool": len(e.Pool), "attempts": attempts}
	}
	writeJSON(w, http.StatusOK, map[string]any{
		"module": m, "state": a.py.moduleState(p, m), "lessons": lessons, "exam": exam, "passing": pyPassing,
		"test": a.pyCards(p, a.py.Tests[m.ID]), "project": a.pyCards(p, []string{a.py.Projects[m.ID]}), "runner": a.runner != nil,
	})
}

func (a *API) pyCertificate(w http.ResponseWriter, r *http.Request) {
	id, p, ok := a.pyLoad(w, r)
	if !ok {
		return
	}
	m := a.py.module[r.PathValue("mid")]
	if m == nil {
		writeErr(w, http.StatusNotFound, "no such module")
		return
	}
	done := p.row("module", m.ID)
	if !done.passed() {
		writeErr(w, http.StatusForbidden, "finish the module (exam, practical test and project) to get its certificate")
		return
	}
	exam := p.row("exam", m.ID)
	test := a.py.testScore(p, m.ID) * 100
	if t := p.row("test", m.ID); t != nil && t.Best > test {
		test = t.Best
	}
	// A code to quote, from a hash so it reveals nothing of the learner id.
	sum := sha256.Sum256([]byte("certificate:" + id + ":" + m.ID))
	code := strings.ToUpper(hex.EncodeToString(sum[:])[:10]) + "-" + strings.ToUpper(strings.TrimPrefix(m.ID, "py-"))
	writeJSON(w, http.StatusOK, map[string]any{
		"name": p.nickname, "module": m.Title, "number": m.Number, "completedAt": done.PassedAt,
		"examBest": exam.Best, "testScore": test, "code": code,
	})
}

type pyQuizRequest struct {
	Learner string   `json:"learner"`
	TZ      string   `json:"tz"`
	Correct int      `json:"correct"`
	Total   int      `json:"total"`
	Wrong   []string `json:"wrong"`
}

func (a *API) pyQuizH(w http.ResponseWriter, r *http.Request) {
	if !a.pyReady(w) {
		return
	}
	l := a.py.lessons[r.PathValue("lid")]
	if l == nil {
		writeErr(w, http.StatusNotFound, "no such lesson")
		return
	}
	var req pyQuizRequest
	if !readJSON(w, r, &req) {
		return
	}
	if !idRe.MatchString(req.Learner) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	if req.Total != len(l.Quiz) || req.Correct < 0 || req.Correct > req.Total || len(req.Wrong) > req.Total {
		writeErr(w, http.StatusBadRequest, "the score doesn't match this quiz")
		return
	}
	res, err := a.pg.PyQuiz(a.course, a.py, req.Learner, l.ID, req.Correct, req.Total, req.Wrong, tzParam(req.TZ))
	if err != nil {
		a.pyFail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, res)
}

func (a *API) pyWrongH(w http.ResponseWriter, r *http.Request) {
	if !a.pyReady(w) {
		return
	}
	var req struct {
		Learner string `json:"learner"`
	}
	if !readJSON(w, r, &req) {
		return
	}
	if !idRe.MatchString(req.Learner) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	h, err := a.pg.PyLoseHeart(a.py, req.Learner, r.PathValue("lid"))
	if errors.Is(err, ErrNoHearts) {
		writeJSON(w, http.StatusConflict, map[string]any{"error": "out of hearts", "hearts": h})
		return
	}
	if err != nil {
		a.pyFail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"hearts": h})
}

func (a *API) pyExamStartH(w http.ResponseWriter, r *http.Request) {
	if !a.pyReady(w) {
		return
	}
	var req struct {
		Learner string `json:"learner"`
	}
	if !readJSON(w, r, &req) {
		return
	}
	if !idRe.MatchString(req.Learner) {
		writeErr(w, http.StatusBadRequest, "invalid learner id")
		return
	}
	mid := r.PathValue("mid")
	if err := a.pg.ensureLearner(context.Background(), req.Learner); err != nil {
		a.fail(w, err)
		return
	}
	sid, qs, err := a.pg.PyExamStart(a.py, req.Learner, mid)
	if err != nil {
		a.pyFail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]any{"session": sid, "questions": qs, "passing": pyPassing, "minutes": int(pyExamLifetime.Minutes())})
}

func (a *API) pyExamSubmitH(w http.ResponseWriter, r *http.Request) {
	if !a.pyReady(w) {
		return
	}
	var req struct {
		Learner string                     `json:"learner"`
		TZ      string                     `json:"tz"`
		Session string                     `json:"session"`
		Answers map[string]json.RawMessage `json:"answers"`
	}
	if !readJSONLimit(w, r, &req, 64<<10) {
		return
	}
	if !idRe.MatchString(req.Learner) || req.Session == "" {
		writeErr(w, http.StatusBadRequest, "invalid learner or session")
		return
	}
	for _, v := range req.Answers {
		if len(v) > pyMaxExamAnswer {
			writeErr(w, http.StatusBadRequest, "answer too long")
			return
		}
	}
	res, err := a.pg.PyExamSubmit(a.course, a.py, req.Learner, r.PathValue("mid"), req.Session, req.Answers, tzParam(req.TZ))
	if err != nil {
		a.pyFail(w, err)
		return
	}
	writeJSON(w, http.StatusOK, res)
}
