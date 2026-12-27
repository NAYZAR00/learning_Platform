package main

import (
	"crypto/rand"
	"encoding/hex"
	"encoding/json"
	"errors"
	"os"
	"path/filepath"
	"strings"
	"sync"
	"time"
)

// Learner is one person's saved settings and progress.
type Learner struct {
	Track        string               `json:"track"`
	HoursPerWeek int                  `json:"hoursPerWeek"`
	Nickname     string               `json:"nickname,omitempty"`
	DailyGoal    int                  `json:"dailyGoal"` // Python Academy XP goal per day
	Done         map[string]bool      `json:"done"`
	Solved       map[string]time.Time `json:"solved,omitempty"` // challenge id -> first solved
	UpdatedAt    time.Time            `json:"updatedAt"`
}

func newLearner() *Learner {
	return &Learner{Track: "app", HoursPerWeek: 8, DailyGoal: 30, Done: map[string]bool{}, Solved: map[string]time.Time{}}
}

// Solution is a learner's latest passing code for a challenge.
type Solution struct {
	ID        string          `json:"id"`
	Challenge string          `json:"challenge"`
	Learner   string          `json:"learner"`
	Code      string          `json:"code"`
	At        time.Time       `json:"at"`
	Votes     map[string]bool `json:"votes"` // learner id -> voted
}

var (
	ErrNotFound = errors.New("not found")
	ErrOwnVote  = errors.New("you cannot vote for your own solution")
)

// Store is where learners, solves, solutions and votes are kept.
// FileStore (JSON files) and PGStore (PostgreSQL) both implement it.
type Store interface {
	Get(id string) (Learner, error)
	All() (map[string]Learner, error)
	Update(id string, fn func(*Learner)) (Learner, error)
	Solve(learnerID, challengeID, code string) (Learner, error)
	Solutions(challengeID string) ([]Solution, error)
	Vote(challengeID, solutionID, voterID string, up bool) error
	SolvedCounts() (map[string]int, error)
	Stats() (int, map[string]int, error)
	Close()
}

// FileStore keeps everything in memory and writes JSON files on every change:
// learners to path, solutions next to it.
type FileStore struct {
	mu        sync.RWMutex
	path      string
	learners  map[string]*Learner
	solutions map[string]*Solution // key: challenge + "|" + learner
}

func OpenStore(path string) (*FileStore, error) {
	s := &FileStore{path: path, learners: map[string]*Learner{}, solutions: map[string]*Solution{}}
	if path == "" {
		return s, nil // memory only (tests)
	}
	if err := readFile(path, &s.learners); err != nil {
		return nil, err
	}
	if err := readFile(s.solutionsPath(), &s.solutions); err != nil {
		return nil, err
	}
	for _, l := range s.learners {
		fillMaps(l)
	}
	return s, nil
}

func (s *FileStore) solutionsPath() string {
	return strings.TrimSuffix(s.path, filepath.Ext(s.path)) + "-solutions.json"
}

func readFile(path string, v any) error {
	b, err := os.ReadFile(path)
	if errors.Is(err, os.ErrNotExist) || (err == nil && len(b) == 0) {
		return nil
	}
	if err != nil {
		return err
	}
	return json.Unmarshal(b, v)
}

// Older saves have no Solved map.
func fillMaps(l *Learner) {
	if l.DailyGoal == 0 {
		l.DailyGoal = 30
	}
	if l.Done == nil {
		l.Done = map[string]bool{}
	}
	if l.Solved == nil {
		l.Solved = map[string]time.Time{}
	}
}

// Get returns a copy of the learner, or defaults if they have never saved.
func (s *FileStore) Get(id string) (Learner, error) {
	s.mu.RLock()
	defer s.mu.RUnlock()
	l, ok := s.learners[id]
	if !ok {
		return *newLearner(), nil
	}
	return copyLearner(l), nil
}

func (s *FileStore) Close() {}

// All returns copies of every learner, by id.
func (s *FileStore) All() (map[string]Learner, error) {
	s.mu.RLock()
	defer s.mu.RUnlock()
	out := make(map[string]Learner, len(s.learners))
	for id, l := range s.learners {
		out[id] = copyLearner(l)
	}
	return out, nil
}

// Update applies fn to the learner and persists the result.
func (s *FileStore) Update(id string, fn func(*Learner)) (Learner, error) {
	s.mu.Lock()
	defer s.mu.Unlock()
	l := s.learnerLocked(id)
	fn(l)
	l.UpdatedAt = time.Now().UTC()
	return copyLearner(l), s.saveLocked()
}

func (s *FileStore) learnerLocked(id string) *Learner {
	l, ok := s.learners[id]
	if !ok {
		l = newLearner()
		s.learners[id] = l
	}
	return l
}

// Solve records a passing solution. The first solve of a challenge is kept
// as the learner's solve time; later solves only replace the shared code.
func (s *FileStore) Solve(learnerID, challengeID, code string) (Learner, error) {
	s.mu.Lock()
	defer s.mu.Unlock()
	now := time.Now().UTC()
	l := s.learnerLocked(learnerID)
	if _, done := l.Solved[challengeID]; !done {
		l.Solved[challengeID] = now
	}
	l.UpdatedAt = now
	key := challengeID + "|" + learnerID
	sol, ok := s.solutions[key]
	if !ok {
		sol = &Solution{ID: newID(), Challenge: challengeID, Learner: learnerID, Votes: map[string]bool{}}
		s.solutions[key] = sol
	}
	if sol.Code != code {
		sol.Code, sol.At = code, now
	}
	return copyLearner(l), s.saveLocked()
}

// Solutions returns copies of all solutions to a challenge.
func (s *FileStore) Solutions(challengeID string) ([]Solution, error) {
	s.mu.RLock()
	defer s.mu.RUnlock()
	var out []Solution
	for _, sol := range s.solutions {
		if sol.Challenge == challengeID {
			c := *sol
			c.Votes = make(map[string]bool, len(sol.Votes))
			for k, v := range sol.Votes {
				c.Votes[k] = v
			}
			out = append(out, c)
		}
	}
	return out, nil
}

// Vote adds or removes a learner's vote on a solution.
func (s *FileStore) Vote(challengeID, solutionID, voterID string, up bool) error {
	s.mu.Lock()
	defer s.mu.Unlock()
	for _, sol := range s.solutions {
		if sol.ID != solutionID || sol.Challenge != challengeID {
			continue
		}
		if sol.Learner == voterID {
			return ErrOwnVote
		}
		if up {
			sol.Votes[voterID] = true
		} else {
			delete(sol.Votes, voterID)
		}
		return s.saveLocked()
	}
	return ErrNotFound
}

// SolvedCounts returns how many learners solved each challenge.
func (s *FileStore) SolvedCounts() (map[string]int, error) {
	s.mu.RLock()
	defer s.mu.RUnlock()
	counts := map[string]int{}
	for _, l := range s.learners {
		for c := range l.Solved {
			counts[c]++
		}
	}
	return counts, nil
}

// Stats counts learners and how many finished each progress key.
func (s *FileStore) Stats() (int, map[string]int, error) {
	s.mu.RLock()
	defer s.mu.RUnlock()
	counts := map[string]int{}
	for _, l := range s.learners {
		for k, v := range l.Done {
			if v {
				counts[k]++
			}
		}
	}
	return len(s.learners), counts, nil
}

func (s *FileStore) saveLocked() error {
	if s.path == "" {
		return nil
	}
	if err := writeFile(s.path, s.learners); err != nil {
		return err
	}
	return writeFile(s.solutionsPath(), s.solutions)
}

func writeFile(path string, v any) error {
	b, err := json.MarshalIndent(v, "", "  ")
	if err != nil {
		return err
	}
	if err := os.MkdirAll(filepath.Dir(path), 0o755); err != nil {
		return err
	}
	tmp := path + ".tmp"
	if err := os.WriteFile(tmp, b, 0o644); err != nil {
		return err
	}
	return os.Rename(tmp, path) // atomic replace
}

func copyLearner(l *Learner) Learner {
	c := *l
	c.Done = make(map[string]bool, len(l.Done))
	for k, v := range l.Done {
		c.Done[k] = v
	}
	c.Solved = make(map[string]time.Time, len(l.Solved))
	for k, v := range l.Solved {
		c.Solved[k] = v
	}
	return c
}

func newID() string {
	b := make([]byte, 8)
	_, _ = rand.Read(b)
	return hex.EncodeToString(b)
}
