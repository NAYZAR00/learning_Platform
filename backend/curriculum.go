package main

import (
	_ "embed"
	"encoding/json"
	"fmt"
	"slices"
)

// The curriculum groups everything there is to learn into stages, and says
// what each unit of the learning path needs first.
//
//go:embed data/curriculum.json
var curriculumJSON []byte

type PathStage struct {
	ID       string      `json:"id"`
	Title    string      `json:"title"`
	Level    string      `json:"level"`
	Icon     string      `json:"icon"`
	Text     string      `json:"text"`
	Requires []string    `json:"requires"` // stages this one builds on
	Units    []string    `json:"units"`    // units of the learning path, in order
	Practice []string    `json:"practice"` // topics in Coding Practice
	Topics   []PathTopic `json:"topics"`
}

// PathTopic is one subject and where it is taught: a path unit, a module of the
// Python course, or both.
type PathTopic struct {
	Title  string `json:"title"`
	Unit   string `json:"unit,omitempty"`
	Module string `json:"module,omitempty"`
}

// addCurriculum reads the stages into the course and checks that every unit
// is in one stage and comes after the units it needs.
func (c *Course) addCurriculum() error {
	if c.Stages == nil {
		var f struct {
			Stages   []PathStage         `json:"stages"`
			Requires map[string][]string `json:"requires"`
		}
		if err := json.Unmarshal(curriculumJSON, &f); err != nil {
			return fmt.Errorf("data/curriculum.json: %w", err)
		}
		c.Stages = f.Stages
		for i := range c.Units {
			c.Units[i].Requires = append([]string{}, f.Requires[c.Units[i].ID]...)
		}
	}
	c.units = map[string]*Unit{}
	for i := range c.Units {
		u := &c.Units[i]
		for _, r := range u.Requires {
			if c.units[r] == nil {
				return fmt.Errorf("unit %s needs %s, which doesn't come before it", u.ID, r)
			}
		}
		c.units[u.ID] = u
	}
	seen := map[string]bool{}
	for _, s := range c.Stages {
		for _, id := range s.Units {
			if c.units[id] == nil || seen[id] {
				return fmt.Errorf("stage %s: unit %s is unknown or in two stages", s.ID, id)
			}
			seen[id] = true
		}
		for _, t := range s.Topics {
			if t.Unit == "" && t.Module == "" || t.Unit != "" && c.units[t.Unit] == nil {
				return fmt.Errorf("stage %s: topic %q isn't taught anywhere", s.ID, t.Title)
			}
		}
	}
	if len(seen) != len(c.Units) {
		return fmt.Errorf("%d units are in no stage", len(c.Units)-len(seen))
	}
	return nil
}

func (u *Unit) doneIn(done map[string]bool) bool {
	return !slices.ContainsFunc(u.Lessons, func(l PathLesson) bool { return !done[l.ID] })
}

// begunIn: whoever began a unit stays in it, also when a new lesson is added
// to a unit before it.
func (u *Unit) begunIn(done map[string]bool) bool {
	return slices.ContainsFunc(u.Lessons, func(l PathLesson) bool { return done[l.ID] })
}

// step is the next step to do in a unit, or "" when it is finished or still
// needs other units.
func (c *Course) step(u *Unit, done map[string]bool) string {
	for _, r := range u.Requires {
		if !c.units[r].doneIn(done) && !u.begunIn(done) {
			return ""
		}
	}
	for _, l := range u.Lessons {
		if !done[l.ID] {
			return l.ID
		}
	}
	return ""
}

// Open lists the steps a learner can start now, one per open unit.
func (c *Course) Open(done map[string]bool) []string {
	out := []string{}
	for i := range c.Units {
		if id := c.step(&c.Units[i], done); id != "" {
			out = append(out, id)
		}
	}
	return out
}

// Next is the step to continue with: the unit already begun, or else the first
// open one. "" when everything is finished.
func (c *Course) Next(done map[string]bool) string {
	open := c.Open(done)
	for _, id := range open {
		if id != c.units[c.lessons[id].Unit].Lessons[0].ID {
			return id
		}
	}
	if len(open) > 0 {
		return open[0]
	}
	return ""
}

// Unlocked reports whether a learner may open a lesson: finished ones, and the
// next step of every unit whose prerequisites are finished.
func (c *Course) Unlocked(id string, done map[string]bool) bool {
	l := c.lessons[id]
	return done[id] || l != nil && c.step(c.units[l.Unit], done) == id
}

// UnitsDone counts the finished units.
func (c *Course) UnitsDone(done map[string]bool) int {
	n := 0
	for i := range c.Units {
		if c.Units[i].doneIn(done) {
			n++
		}
	}
	return n
}
