package main

import (
	"embed"
	"encoding/json"
	"fmt"
	"strings"
	"time"
)

// Lesson screens, one file per unit: data/lessons/u1.json holds {"u1-l1": {...}, ...}.
// They are written in content/lessons_u1_3.py and checked by content/verify_lessons.py.
//
//go:embed data/lessons/*.json
var lessonFiles embed.FS

// LessonContent is what a lesson screen shows: an objective, a short
// explanation with an example, then the exercises.
type LessonContent struct {
	Objective string     `json:"objective"`
	Explain   []string   `json:"explain"`
	Example   string     `json:"example"`
	Exercises []Exercise `json:"exercises"`
}

// Exercise is one question. Which fields are used depends on Type:
//
//	choice, output: Options and Answer (index); choice may show Code
//	blanks:         Code with ___ gaps, Bank of words, Answers in order
//	arrange:        Lines in the right order, Distractors that don't belong
//	error:          Code and Answer (0-based line with the mistake)
//	match:          Pairs of [left, right]
//	write:          Starter code and Tests (run in the browser); Solution stays on the server
type Exercise struct {
	Type        string      `json:"type"`
	Prompt      string      `json:"prompt"`
	Code        string      `json:"code,omitempty"`
	Options     []string    `json:"options,omitempty"`
	Answer      *int        `json:"answer,omitempty"`
	Bank        []string    `json:"bank,omitempty"`
	Answers     []string    `json:"answers,omitempty"`
	Lines       []string    `json:"lines,omitempty"`
	Distractors []string    `json:"distractors,omitempty"`
	Pairs       [][2]string `json:"pairs,omitempty"`
	Expect      *string     `json:"expect,omitempty"`
	Starter     string      `json:"starter,omitempty"`
	Tests       string      `json:"tests,omitempty"`
	Solution    string      `json:"solution,omitempty"`
	Hint        string      `json:"hint,omitempty"`
	Explain     string      `json:"explain,omitempty"`
	Raises      string      `json:"raises,omitempty"`
}

func loadLessonFiles() (map[string]*LessonContent, error) {
	files, err := lessonFiles.ReadDir("data/lessons")
	if err != nil {
		return nil, err
	}
	out := map[string]*LessonContent{}
	for _, f := range files {
		b, err := lessonFiles.ReadFile("data/lessons/" + f.Name())
		if err != nil {
			return nil, err
		}
		var part map[string]*LessonContent
		if err := json.Unmarshal(b, &part); err != nil {
			return nil, fmt.Errorf("%s: %w", f.Name(), err)
		}
		for id, lc := range part {
			if out[id] != nil {
				return nil, fmt.Errorf("lesson %s appears twice", id)
			}
			out[id] = lc
		}
	}
	return out, nil
}

func (lc *LessonContent) validate() error {
	if lc.Objective == "" || len(lc.Explain) == 0 || len(lc.Exercises) == 0 {
		return fmt.Errorf("needs an objective, an explanation and exercises")
	}
	for i, e := range lc.Exercises {
		bad := func(msg string) error { return fmt.Errorf("exercise %d (%s): %s", i+1, e.Type, msg) }
		if e.Prompt == "" {
			return bad("no prompt")
		}
		switch e.Type {
		case "choice", "output":
			if len(e.Options) < 2 || e.Answer == nil || *e.Answer < 0 || *e.Answer >= len(e.Options) {
				return bad("needs options and a valid answer")
			}
		case "blanks":
			if strings.Count(e.Code, "___") != len(e.Answers) || len(e.Answers) == 0 {
				return bad("needs one answer per ___ gap")
			}
		case "arrange":
			if len(e.Lines) < 2 {
				return bad("needs at least two lines")
			}
		case "error":
			if e.Answer == nil || *e.Answer < 0 || *e.Answer >= len(strings.Split(e.Code, "\n")) {
				return bad("answer must be a line of the code")
			}
		case "match":
			if len(e.Pairs) < 3 {
				return bad("needs at least three pairs")
			}
		case "write":
			if e.Tests == "" {
				return bad("needs tests")
			}
		default:
			return bad("unknown type")
		}
	}
	return nil
}

// LessonScreen is a lesson as the browser gets it.
type LessonScreen struct {
	ID        string     `json:"id"`
	Kind      string     `json:"kind"`
	Title     string     `json:"title"`
	XP        int        `json:"xp"`
	Unit      unitBrief  `json:"unit"`
	Objective string     `json:"objective"`
	Explain   []string   `json:"explain"`
	Example   string     `json:"example"`
	Exercises []Exercise `json:"exercises"`
	Review    bool       `json:"review"` // already completed: no hearts lost, one restored
	Hearts    Hearts     `json:"hearts"`
}

type unitBrief struct {
	ID     string `json:"id"`
	Number int    `json:"number"`
	Title  string `json:"title"`
	Color  string `json:"color"`
}

// Screen builds the lesson screen for a path node. Checkpoints take two
// exercises from each lesson of their unit (none that need code to be run).
func (c *Course) Screen(id string) (*LessonScreen, bool) {
	l := c.lessons[id]
	if l == nil || !l.Ready {
		return nil, false
	}
	var u *Unit
	for i := range c.Units {
		if c.Units[i].ID == l.Unit {
			u = &c.Units[i]
		}
	}
	s := &LessonScreen{ID: l.ID, Kind: l.Kind, Title: l.Title, XP: l.XP,
		Unit: unitBrief{u.ID, u.Number, u.Title, u.Color}}
	if l.Kind == "checkpoint" {
		s.Objective = fmt.Sprintf("Show what you learned in unit %d: %s.", u.Number, u.Title)
		s.Explain = []string{"This checkpoint mixes questions from every lesson in the unit. Take your time: there's no new material."}
		for _, ul := range u.Lessons {
			if ul.Kind != "lesson" {
				continue
			}
			var pool []Exercise
			for _, e := range c.Content[ul.ID].Exercises {
				if e.Type != "write" {
					pool = append(pool, e)
				}
			}
			if len(pool) > 0 {
				s.Exercises = append(s.Exercises, pool[1%len(pool)], pool[len(pool)-1])
			}
		}
	} else {
		lc := c.Content[id]
		s.Objective, s.Explain, s.Example = lc.Objective, lc.Explain, lc.Example
		s.Exercises = append([]Exercise(nil), lc.Exercises...)
	}
	for i := range s.Exercises {
		s.Exercises[i].Solution = "" // learners solve it themselves
	}
	return s, true
}

// ---------- Hearts ----------

const (
	MaxHearts   = 5
	HeartRefill = 30 * time.Minute
)

var ErrNoHearts = fmt.Errorf("no hearts left: wait for one to refill, or practise a lesson you've finished")

type Hearts struct {
	Count  int        `json:"count"`
	Max    int        `json:"max"`
	NextAt *time.Time `json:"nextAt"` // when the next heart refills; null when full
}

// HeartsNow works out the hearts a learner has now from the stored count
// and the time the refill clock started. It returns the count, the refill
// clock to store if the count changes, and the public view.
func HeartsNow(stored int, at, now time.Time) (int, time.Time, Hearts) {
	if stored >= MaxHearts {
		return MaxHearts, now, Hearts{Count: MaxHearts, Max: MaxHearts}
	}
	gained := int(now.Sub(at) / HeartRefill)
	if gained < 0 {
		gained = 0
	}
	n := min(MaxHearts, stored+gained)
	if n == MaxHearts {
		return n, now, Hearts{Count: n, Max: MaxHearts}
	}
	clock := at.Add(time.Duration(gained) * HeartRefill)
	next := clock.Add(HeartRefill)
	return n, clock, Hearts{Count: n, Max: MaxHearts, NextAt: &next}
}
