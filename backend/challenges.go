package main

import (
	_ "embed"
	"encoding/json"
	"fmt"
)

//go:embed data/challenges.json
var challengesJSON []byte

// Challenge is a coding exercise checked by Python tests in the browser.
type Challenge struct {
	ID          string   `json:"id"`
	Stage       string   `json:"stage"`
	Title       string   `json:"title"`
	Level       int      `json:"level"`  // 1 (easy) to 4 (hardest)
	Points      int      `json:"points"` // 2, 4, 8 or 16
	Description []string `json:"description"`
	Starter     string   `json:"starter"`
	Tests       string   `json:"tests"` // calls check(...) and check_raises(...)
}

// loadChallenges reads the challenges built into the binary.
func loadChallenges() ([]Challenge, error) {
	var list []Challenge
	if err := json.Unmarshal(challengesJSON, &list); err != nil {
		return nil, fmt.Errorf("parse challenges: %w", err)
	}
	return list, nil
}

// indexChallenges checks each challenge, sets its points and maps it by id.
func indexChallenges(list []Challenge, r *Roadmap) ([]Challenge, map[string]*Challenge, error) {
	stages := map[string]bool{}
	for _, s := range r.Stages {
		stages[s.ID] = true
	}
	byID := map[string]*Challenge{}
	for i := range list {
		c := &list[i]
		if c.Level < 1 || c.Level > 4 || !stages[c.Stage] || byID[c.ID] != nil {
			return nil, nil, fmt.Errorf("challenge %q: bad level, stage or duplicate id", c.ID)
		}
		c.Points = 1 << c.Level
		byID[c.ID] = c
	}
	return list, byID, nil
}

// Rank titles, from the most points needed to the least.
var ranks = []struct {
	Min  int
	Name string
}{
	{120, "Master"}, {70, "Expert"}, {36, "Specialist"}, {16, "Practitioner"}, {4, "Apprentice"}, {0, "Newcomer"},
}

// rankFor returns the rank title and the points needed for the next one (0 at the top).
func rankFor(points int) (string, int) {
	for i, r := range ranks {
		if points >= r.Min {
			if i == 0 {
				return r.Name, 0
			}
			return r.Name, ranks[i-1].Min
		}
	}
	return ranks[len(ranks)-1].Name, ranks[len(ranks)-2].Min
}
