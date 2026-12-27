package main

import (
	"encoding/json"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"strings"
	"sync"
	"testing"
	"time"
)

func TestMissionRules(t *testing.T) {
	c, err := loadCourse()
	if err != nil {
		t.Fatal(err)
	}
	bank, err := loadPracticeFile()
	if err != nil {
		t.Fatal(err)
	}
	a := &API{course: c, practice: bank}
	for _, cat := range bank.Categories {
		if missionSetups[cat.ID].Text == "" {
			t.Errorf("mission %q has no text", cat.ID)
		}
	}
	find := func(l []PracticeMission, id string) PracticeMission {
		for _, m := range l {
			if m.ID == id {
				return m
			}
		}
		t.Fatalf("no mission %q", id)
		return PracticeMission{}
	}
	solved := func(ids ...string) map[string]*PracticeStatus {
		out := map[string]*PracticeStatus{}
		for _, id := range ids {
			out[id] = &PracticeStatus{Status: "solved"}
		}
		return out
	}

	fresh := a.buildMissions(nil, nil, nil)
	locked := []string{}
	for _, m := range fresh {
		if m.Locked {
			locked = append(locked, m.ID)
		}
		if m.Total != 3 || m.Status != "new" || m.Chest != "locked" {
			t.Errorf("fresh mission: %+v", m)
		}
	}
	if got := strings.Join(locked, " "); got != "algorithms math data ml ai" {
		t.Errorf("locked for a new learner: %s", got)
	}

	some := a.buildMissions(solved("compose", "scope-surprise"), nil, nil)
	if m := find(some, "functions"); m.Status != "started" || m.Solved != 2 || m.Chest != "locked" {
		t.Errorf("functions: %+v", m)
	}
	if find(some, "math").Locked || !find(some, "ml").Locked {
		t.Error("two Functions challenges should open Mathematics, and nothing more")
	}

	all := a.buildMissions(solved("compose", "scope-surprise", "memoize"), nil, map[string]time.Time{"loops": time.Now()})
	if m := find(all, "functions"); m.Status != "done" || m.Chest != "ready" {
		t.Errorf("finished mission: %+v", m)
	}
	if find(all, "loops").Chest != "open" {
		t.Error("an opened chest should stay open")
	}

	// Reaching the subject on the learning path opens its mission as well.
	lessons := map[string]bool{}
	for _, s := range c.Stages {
		if s.ID == "foundations" {
			for _, uid := range s.Units {
				for _, l := range c.units[uid].Lessons {
					lessons[l.ID] = true
				}
			}
		}
	}
	path := a.buildMissions(nil, lessons, nil)
	if find(path, "math").Locked || find(path, "data").Locked || !find(path, "ml").Locked {
		t.Error("finishing the foundations should open Mathematics and NumPy, not Machine Learning")
	}
	// What was started stays open.
	if find(a.buildMissions(map[string]*PracticeStatus{"relu": {Status: "attempted"}}, nil, nil), "ai").Locked {
		t.Error("a started mission was locked")
	}
}

func TestChest(t *testing.T) {
	loadDotEnv(".env")
	if os.Getenv("TEST_DATABASE_URL") == "" {
		t.Skip("TEST_DATABASE_URL not set")
	}
	pg := testStore(t, "").(*PGStore)
	c, _ := loadCourse()
	rm, _ := loadRoadmap()
	chs, _ := loadChallenges()
	api, _ := NewAPI(rm, chs, pg)
	api.EnableAcademy(pg, c)
	bank, err := loadPracticeBank(pg, true)
	if err != nil {
		t.Fatal(err)
	}
	api.practice = bank
	srv := httptest.NewServer(api.Routes())
	defer srv.Close()
	me := "chest-learner-1"
	open := func(mid string) (int, map[string]any) {
		res, err := http.Post(srv.URL+"/api/practice/missions/"+mid+"/chest", "application/json", strings.NewReader(`{"learner":"`+me+`","tz":"UTC"}`))
		if err != nil {
			t.Error(err)
			return 0, nil
		}
		defer res.Body.Close()
		b, _ := io.ReadAll(res.Body)
		var m map[string]any
		_ = json.Unmarshal(b, &m)
		return res.StatusCode, m
	}
	ok := RunResult{Results: []TestResult{{Name: "t", OK: true}}}
	for i, id := range []string{"count-vowels", "collatz-steps", "pair-count"} {
		if st, _ := open("loops"); st != 409 {
			t.Fatalf("chest opened after %d challenges: %d", i, st)
		}
		if _, err := pg.PracticeSubmit(c, me, bank.byID[id], "x", ok, time.UTC); err != nil {
			t.Fatal(err)
		}
	}
	if m, unlocked, err := api.missionAfterSolve(me, bank.byID["pair-count"]); err != nil || m.Chest != "ready" || len(unlocked) != 0 {
		t.Fatalf("after the last solve: %+v %v %v", m, unlocked, err)
	}
	items, err := api.notifications(t.Context(), me, time.UTC)
	if err != nil {
		t.Fatal(err)
	}
	found := false
	for _, n := range items {
		found = found || n.ID == "chest:loops"
	}
	if !found {
		t.Error("no notification about the waiting chest")
	}

	// Many clicks at once pay one time.
	var wg sync.WaitGroup
	var mu sync.Mutex
	paid := 0.0
	for range 6 {
		wg.Go(func() {
			st, m := open("loops")
			mu.Lock()
			defer mu.Unlock()
			if st != 200 {
				t.Errorf("open: %d %v", st, m)
				return
			}
			paid += m["xp"].(float64)
		})
	}
	wg.Wait()
	if paid != XPChest {
		t.Errorf("paid %v XP, want %d", paid, XPChest)
	}
	st, m := open("loops")
	badge := false
	for _, b := range m["summary"].(map[string]any)["badges"].([]any) {
		b := b.(map[string]any)
		badge = badge || b["id"] == "chest-1" && b["earnedAt"] != nil
	}
	if st != 200 || m["xp"].(float64) != 0 || !badge {
		t.Errorf("second look: %d xp=%v badge=%v", st, m["xp"], badge)
	}
	if st, _ := open("nope"); st != 404 {
		t.Errorf("unknown mission: %d", st)
	}
}
