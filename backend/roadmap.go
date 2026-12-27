package main

import (
	_ "embed"
	"encoding/json"
	"fmt"
)

//go:embed data/roadmap.json
var roadmapJSON []byte

type Track struct {
	ID   string `json:"id"`
	Name string `json:"name"`
}

// Topic is one tutorial page.
type Topic struct {
	Title   string   `json:"title"`
	Detail  string   `json:"detail"`
	Body    []string `json:"body"`    // paragraphs; `backticks` mark code
	Example Example  `json:"example"` // shown in the Example box
	Note    string   `json:"note,omitempty"`
	Quiz    Quiz     `json:"quiz"`

	Sections []Section `json:"sections"` // "How it works", "In practice"
	Points   []string  `json:"points"`   // key points
	Mistakes []string  `json:"mistakes"` // common mistakes
}

type Section struct {
	Heading string   `json:"heading"`
	Body    []string `json:"body"`
}

type Example struct {
	Lang     string `json:"lang"`     // "python" or "bash"
	Runnable bool   `json:"runnable"` // can run in the browser with Pyodide
	Code     string `json:"code"`
}

// Quiz is a practice question; Answer is the index of the right option.
type Quiz struct {
	Question string   `json:"question"`
	Options  []string `json:"options"`
	Answer   int      `json:"answer"`
	Why      string   `json:"why"`
}

type Resource struct {
	Title string `json:"title"`
	URL   string `json:"url"`
	Note  string `json:"note"`
}

type Lesson struct {
	Title   string   `json:"title"`
	Minutes int      `json:"minutes"`
	Setup   string   `json:"setup"`
	Goal    string   `json:"goal"` // what you will learn
	Steps   []string `json:"steps"`
	Code    string   `json:"code"`
	Explain []string `json:"explain"` // how the code works
	// Expected describes the output; Troubleshoot lists fixes for common problems.
	Expected     string   `json:"expected"`
	Troubleshoot []string `json:"troubleshoot"`
	Next         []string `json:"next"`

	// Runnable lessons can run in the browser with Pyodide; Packages are
	// Pyodide packages to load first. RunNote explains why one cannot.
	Runnable bool     `json:"runnable"`
	Packages []string `json:"packages,omitempty"`
	RunNote  string   `json:"runNote,omitempty"`
}

type Stage struct {
	ID        string     `json:"id"`
	Name      string     `json:"name"`
	Short     string     `json:"short"`
	Hours     int        `json:"hours"`
	Core      []string   `json:"core"`
	Why       string     `json:"why"`
	Topics    []Topic    `json:"topics"`
	Resources []Resource `json:"resources"`
	Project   string     `json:"project"`
	Lesson    Lesson     `json:"lesson"`
}

type Roadmap struct {
	Tracks []Track `json:"tracks"`
	Stages []Stage `json:"stages"`

	keys   map[string]bool // every valid progress key
	tracks map[string]bool
}

// LessonKey is the progress key for a stage's practical lesson.
func LessonKey(stageID string) string { return stageID + "-L" }

// TopicKey is the progress key for topic i of a stage.
func TopicKey(stageID string, i int) string { return fmt.Sprintf("%s-%d", stageID, i) }

// loadRoadmap reads the roadmap built into the binary from data/roadmap.json.
func loadRoadmap() (*Roadmap, error) {
	var r Roadmap
	if err := json.Unmarshal(roadmapJSON, &r); err != nil {
		return nil, fmt.Errorf("parse roadmap: %w", err)
	}
	r.index()
	return &r, nil
}

// index builds the lookup tables used to validate progress keys and tracks.
func (r *Roadmap) index() {
	r.keys = map[string]bool{}
	r.tracks = map[string]bool{}
	for _, t := range r.Tracks {
		r.tracks[t.ID] = true
	}
	for _, s := range r.Stages {
		r.keys[LessonKey(s.ID)] = true
		for i := range s.Topics {
			r.keys[TopicKey(s.ID, i)] = true
		}
	}
}

func (r *Roadmap) ValidKey(k string) bool   { return r.keys[k] }
func (r *Roadmap) ValidTrack(t string) bool { return r.tracks[t] }
