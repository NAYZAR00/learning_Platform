package main

// Python Academy: the course outline and the game rules (XP, levels,
// streaks, daily missions, the weekly goal and badges). Everything here is
// plain functions over data, so it can be tested without a database.

import (
	_ "embed"
	"encoding/json"
	"fmt"
	"sort"
	"time"
	_ "time/tzdata" // time zones work even where the system has no zoneinfo
)

//go:embed data/academy.json
var academyJSON []byte

// XP rewards.
const (
	XPLesson    = 10 // a lesson; checkpoints give their own XP
	XPExercise  = 5  // each exercise answered correctly
	XPChallenge = 20 // a challenge node or a coding challenge, first time only
	XPMission   = 30 // each daily mission
	XPWeekly    = 50 // the weekly goal
	maxFreezes  = 2
)

type Course struct {
	Units  []Unit      `json:"units"`
	Stages []PathStage `json:"stages"`

	units map[string]*Unit

	lessons map[string]*PathLesson
	order   []string // every path node in order

	// Content holds the lesson screens that are written so far, by lesson id.
	// Checkpoints have none of their own: they are built from their unit.
	Content map[string]*LessonContent `json:"-"`

	Badges []badgeDef `json:"-"` // nil: the built-in ones
}

type Unit struct {
	ID          string       `json:"id"`
	Number      int          `json:"number"`
	Title       string       `json:"title"`
	Description string       `json:"description"`
	Color       string       `json:"color"`    // green, blue, orange, red or yellow
	Requires    []string     `json:"requires"` // units to finish first
	Lessons     []PathLesson `json:"lessons"`
}

// PathLesson is one circle on the learning path.
type PathLesson struct {
	ID    string `json:"id"`
	Kind  string `json:"kind"` // lesson, challenge or checkpoint
	Title string `json:"title"`
	XP    int    `json:"xp"`
	Unit  string `json:"-"`
	Ready bool   `json:"ready"` // its lesson screen exists
}

func loadCourse() (*Course, error) {
	var c Course
	if err := json.Unmarshal(academyJSON, &c); err != nil {
		return nil, fmt.Errorf("parse academy: %w", err)
	}
	content, err := loadLessonFiles()
	if err != nil {
		return nil, err
	}
	c.Content = content
	return &c, c.index()
}

func (c *Course) index() error {
	c.lessons = map[string]*PathLesson{}
	c.order = nil
	for i := range c.Units {
		u := &c.Units[i]
		for j := range u.Lessons {
			l := &u.Lessons[j]
			if l.Kind != "lesson" && l.Kind != "challenge" && l.Kind != "checkpoint" {
				return fmt.Errorf("lesson %s: unknown kind %q", l.ID, l.Kind)
			}
			if c.lessons[l.ID] != nil {
				return fmt.Errorf("duplicate lesson id %s", l.ID)
			}
			l.Unit = u.ID
			c.lessons[l.ID] = l
			c.order = append(c.order, l.ID)
		}
	}
	for id, lc := range c.Content {
		l := c.lessons[id]
		if l == nil {
			return fmt.Errorf("content for unknown lesson %s", id)
		}
		if l.Kind == "checkpoint" {
			return fmt.Errorf("%s: checkpoints are built from their unit and take no content", id)
		}
		if err := lc.validate(); err != nil {
			return fmt.Errorf("%s: %w", id, err)
		}
	}
	// A checkpoint is ready once every other step of its unit is.
	for i := range c.Units {
		u := &c.Units[i]
		all := true
		for j := range u.Lessons {
			l := &u.Lessons[j]
			l.Ready = c.Content[l.ID] != nil
			if l.Kind != "checkpoint" && !l.Ready {
				all = false
			}
		}
		for j := range u.Lessons {
			if u.Lessons[j].Kind == "checkpoint" {
				u.Lessons[j].Ready = all
			}
		}
	}
	return c.addCurriculum()
}

// ---------- Levels ----------

// LevelStart is the total XP needed to reach level n: 0, 50, 150, 300, 500…
func LevelStart(n int) int { return 25 * n * (n - 1) }

func LevelFor(xp int) int {
	n := 1
	for LevelStart(n+1) <= xp {
		n++
	}
	return n
}

// ---------- Days and streaks ----------

// Day is a calendar date in the learner's time zone, "2026-12-16".
type Day = string

const dayFmt = "2006-01-02"

func dayOf(t time.Time, loc *time.Location) Day { return t.In(loc).Format(dayFmt) }

func addDays(d Day, n int) Day {
	t, _ := time.Parse(dayFmt, d)
	return t.AddDate(0, 0, n).Format(dayFmt)
}

func daysBetween(a, b Day) int {
	ta, _ := time.Parse(dayFmt, a)
	tb, _ := time.Parse(dayFmt, b)
	return int(tb.Sub(ta).Hours() / 24)
}

// weekStart is the Monday on or before d.
func weekStart(d Day) Day {
	t, _ := time.Parse(dayFmt, d)
	back := (int(t.Weekday()) + 6) % 7
	return t.AddDate(0, 0, -back).Format(dayFmt)
}

// Streak counts consecutive active days ending today, or ending yesterday if
// the learner has not practised yet today (the streak is then "at risk").
// A frozen day keeps the streak going without adding to it.
func Streak(active, frozen map[Day]bool, today Day) (current int, activeToday bool) {
	activeToday = active[today]
	d := today
	if !activeToday {
		d = addDays(today, -1)
	}
	for {
		switch {
		case active[d]:
			current++
		case frozen[d]:
		default:
			return current, activeToday
		}
		d = addDays(d, -1)
	}
}

// LongestStreak is the longest run of active days, with frozen days bridging gaps.
func LongestStreak(active, frozen map[Day]bool) int {
	var days []Day
	for d := range active {
		days = append(days, d)
	}
	sort.Strings(days)
	best, run := 0, 0
	var last Day
	for _, d := range days {
		if last != "" && bridged(last, d, frozen) {
			run++
		} else {
			run = 1
		}
		if run > best {
			best = run
		}
		last = d
	}
	return best
}

func bridged(from, to Day, frozen map[Day]bool) bool {
	for d := addDays(from, 1); d < to; d = addDays(d, 1) {
		if !frozen[d] {
			return false
		}
	}
	return true
}

// FreezesNeeded says which missed days a streak freeze should cover when the
// learner practises on today after last practising on lastActive. It returns
// nil if there is no gap, or if the gap is too long for the freezes they have.
func FreezesNeeded(lastActive, today Day, freezes int, frozen map[Day]bool) []Day {
	if lastActive == "" || lastActive >= today {
		return nil
	}
	var missing []Day
	for d := addDays(lastActive, 1); d < today; d = addDays(d, 1) {
		if !frozen[d] {
			missing = append(missing, d)
		}
	}
	if len(missing) == 0 || len(missing) > freezes {
		return nil
	}
	return missing
}

// ---------- Missions ----------

// DayCounts is what a learner did on one day.
type DayCounts struct {
	LearnXP    int // XP from lessons, exercises and challenges
	Lessons    int
	Exercises  int
	Challenges int
	Quizzes    int // the mini quiz
}

type Mission struct {
	ID       string `json:"id"`
	Title    string `json:"title"`
	Icon     string `json:"icon"`
	Progress int    `json:"progress"`
	Target   int    `json:"target"`
	Done     bool   `json:"done"`
	XP       int    `json:"xp"`
}

type missionDef struct {
	id, title, icon string
	target          int
	value           func(DayCounts) int
}

// One mission of each kind a day: learn something, practise it, check it. The
// first two change from day to day, and at different speeds.
var (
	learnMissions = []missionDef{
		{"lessons1", "Complete a lesson", "book", 1, func(c DayCounts) int { return c.Lessons }},
		{"lessons2", "Complete 2 lessons", "book", 2, func(c DayCounts) int { return c.Lessons }},
	}
	practiceMissions = []missionDef{
		{"challenge1", "Solve a coding challenge", "code", 1, func(c DayCounts) int { return c.Challenges }},
		{"exercises10", "Answer 10 exercises correctly", "target", 10, func(c DayCounts) int { return c.Exercises }},
		{"exercises20", "Answer 20 exercises correctly", "target", 20, func(c DayCounts) int { return c.Exercises }},
	}
	quizMission = missionDef{"quiz", "Complete the mini quiz", "help", 1, func(c DayCounts) int { return c.Quizzes }}
)

// Missions are the three daily missions for a day.
func Missions(day Day, c DayCounts) []Mission {
	t, _ := time.Parse(dayFmt, day)
	n := int(t.Unix() / 86400)
	defs := []missionDef{learnMissions[n%len(learnMissions)], practiceMissions[n%len(practiceMissions)], quizMission}
	out := make([]Mission, len(defs))
	for i, d := range defs {
		v := min(d.value(c), d.target)
		out[i] = Mission{ID: d.id, Title: d.title, Icon: d.icon, Progress: v, Target: d.target, Done: v >= d.target, XP: XPMission}
	}
	return out
}

func missionRef(day Day, id string) string { return "m:" + day + ":" + id }
func weeklyRef(day Day) string             { return "w:" + weekStart(day) }

// ---------- Badges ----------

// Stats are the totals badges are judged on.
type Stats struct {
	XP, Lessons, Challenges, Checkpoints, Missions, Streak, UnitsDone int
	// Coding Practice
	CodeSolved, CodeHard, CodeFix, CodeOptimize, CodeTopics, Chests int
	// Python Programming course
	CourseQuizzes, CourseModules, CoursePerfectExams int
	// Projects, including the ones in course modules
	Projects           int
	Capstone, MathDone bool
}

type Badge struct {
	ID          string     `json:"id"`
	Title       string     `json:"title"`
	Description string     `json:"description"`
	Icon        string     `json:"icon"`
	Color       string     `json:"color"`
	EarnedAt    *time.Time `json:"earnedAt"`
}

type badgeDef struct {
	Badge
	Metric string // what is counted, from badgeMetrics
	Target int
	hidden bool // can't be earned any more, but stays with those who have it
}

func (d badgeDef) earned(s Stats) bool {
	m, ok := badgeMetrics[d.Metric]
	return ok && !d.hidden && m.value(s) >= d.Target
}

type badgeMetric struct {
	Label string
	value func(Stats) int
}

func yes(b bool) int {
	if b {
		return 1
	}
	return 0
}

var badgeMetrics = map[string]badgeMetric{
	"xp":            {"XP earned", func(s Stats) int { return s.XP }},
	"streak":        {"Days in a row", func(s Stats) int { return s.Streak }},
	"lessons":       {"Steps finished on the learning path", func(s Stats) int { return s.Lessons }},
	"challenges":    {"Coding challenges solved, of every kind", func(s Stats) int { return s.Challenges }},
	"checkpoints":   {"Unit checkpoints passed", func(s Stats) int { return s.Checkpoints }},
	"units":         {"Units finished", func(s Stats) int { return s.UnitsDone }},
	"missions":      {"Daily missions finished", func(s Stats) int { return s.Missions }},
	"code":          {"Practice challenges solved", func(s Stats) int { return s.CodeSolved }},
	"codeHard":      {"Hard practice challenges solved", func(s Stats) int { return s.CodeHard }},
	"codeFix":       {"Fix-the-bugs challenges solved", func(s Stats) int { return s.CodeFix }},
	"codeOptimize":  {"Optimize-the-code challenges solved", func(s Stats) int { return s.CodeOptimize }},
	"codeTopics":    {"Topics with an Easy, a Medium and a Hard solved", func(s Stats) int { return s.CodeTopics }},
	"chests":        {"Treasure chests opened", func(s Stats) int { return s.Chests }},
	"courseQuizzes": {"Python course quizzes passed", func(s Stats) int { return s.CourseQuizzes }},
	"courseModules": {"Python course modules finished", func(s Stats) int { return s.CourseModules }},
	"perfectExams":  {"Module exams with 100%", func(s Stats) int { return s.CoursePerfectExams }},
	"projects":      {"Projects finished", func(s Stats) int { return s.Projects }},
	"capstone":      {"The capstone project finished (1 = yes)", func(s Stats) int { return yes(s.Capstone) }},
	"math":          {"The Mathematics for AI unit finished (1 = yes)", func(s Stats) int { return yes(s.MathDone) }},
}

// badges are the ones to show and award: the built-in ones, unless edited.
func (c *Course) badges() []badgeDef {
	if c.Badges != nil {
		return c.Badges
	}
	return badgeDefs
}

var badgeDefs = []badgeDef{
	{Badge{ID: "first-lesson", Title: "First steps", Description: "Complete your first lesson", Icon: "sprout", Color: "green"}, "lessons", 1, false},
	{Badge{ID: "streak-3", Title: "On a roll", Description: "Reach a 3-day streak", Icon: "flame", Color: "orange"}, "streak", 3, false},
	{Badge{ID: "streak-7", Title: "Week warrior", Description: "Reach a 7-day streak", Icon: "flame", Color: "red"}, "streak", 7, false},
	{Badge{ID: "streak-30", Title: "Unstoppable", Description: "Reach a 30-day streak", Icon: "flame", Color: "yellow"}, "streak", 30, false},
	{Badge{ID: "xp-100", Title: "Century", Description: "Earn 100 XP", Icon: "bolt", Color: "yellow"}, "xp", 100, false},
	{Badge{ID: "xp-500", Title: "High scorer", Description: "Earn 500 XP", Icon: "bolt", Color: "orange"}, "xp", 500, false},
	{Badge{ID: "xp-1000", Title: "XP legend", Description: "Earn 1,000 XP", Icon: "crown", Color: "yellow"}, "xp", 1000, false},
	{Badge{ID: "challenger", Title: "Challenger", Description: "Solve your first coding challenge", Icon: "code", Color: "blue"}, "challenges", 1, false},
	{Badge{ID: "checkpoint", Title: "Checkpoint cleared", Description: "Pass a unit checkpoint", Icon: "flag", Color: "blue"}, "checkpoints", 1, false},
	{Badge{ID: "unit-1", Title: "Unit complete", Description: "Finish every step of a unit", Icon: "trophy", Color: "green"}, "units", 1, false},
	{Badge{ID: "missions-1", Title: "On a mission", Description: "Complete a daily mission", Icon: "target", Color: "red"}, "missions", 1, false},
	{Badge{ID: "code-10", Title: "Problem solver", Description: "Solve 10 practice challenges", Icon: "code", Color: "blue"}, "code", 10, false},
	{Badge{ID: "code-25", Title: "Code machine", Description: "Solve 25 practice challenges", Icon: "code", Color: "green"}, "code", 25, false},
	{Badge{ID: "code-hard", Title: "Hard hitter", Description: "Solve a Hard practice challenge", Icon: "trophy", Color: "red"}, "codeHard", 1, false},
	{Badge{ID: "code-bugs", Title: "Bug hunter", Description: "Solve 3 Fix-the-bugs challenges", Icon: "target", Color: "orange"}, "codeFix", 3, false},
	{Badge{ID: "code-speed", Title: "Optimizer", Description: "Solve an Optimize-the-code challenge", Icon: "bolt", Color: "yellow"}, "codeOptimize", 1, false},
	{Badge{ID: "code-topic", Title: "Topic master", Description: "Solve Easy, Medium and Hard in one topic", Icon: "crown", Color: "blue"}, "codeTopics", 1, false},
	{Badge{ID: "chest-1", Title: "Treasure hunter", Description: "Open your first treasure chest", Icon: "chest", Color: "yellow"}, "chests", 1, false},
	{Badge{ID: "chest-6", Title: "Treasure keeper", Description: "Open 6 treasure chests", Icon: "chest", Color: "orange"}, "chests", 6, false},
	{Badge{ID: "py-lesson", Title: "Course starter", Description: "Pass your first Python course lesson quiz", Icon: "book", Color: "green"}, "courseQuizzes", 1, false},
	{Badge{ID: "py-lessons-8", Title: "Eager learner", Description: "Pass 8 Python course lesson quizzes", Icon: "book", Color: "blue"}, "courseQuizzes", 8, false},
	{Badge{ID: "py-module", Title: "Module master", Description: "Complete a module of the Python course", Icon: "trophy", Color: "yellow"}, "courseModules", 1, false},
	{Badge{ID: "py-exam-100", Title: "Perfect exam", Description: "Score 100% in a module exam", Icon: "crown", Color: "orange"}, "perfectExams", 1, false},
	{Badge{ID: "builder", Title: "Builder", Description: "Finish your first project", Icon: "cube", Color: "green"}, "projects", 1, false},
	{Badge{ID: "builder-5", Title: "Portfolio", Description: "Finish 5 projects", Icon: "cube", Color: "blue"}, "projects", 5, false},
	{Badge{ID: "capstone", Title: "Capstone", Description: "Finish the final capstone project", Icon: "crown", Color: "red"}, "capstone", 1, false},
	{Badge{ID: "ai-ready", Title: "AI ready", Description: "Finish the Mathematics for AI unit", Icon: "brain", Color: "blue"}, "math", 1, false},
}
