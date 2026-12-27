package main

import (
	"context"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// Tests use PostgreSQL when TEST_DATABASE_URL is set (in the environment or
// .env), and the JSON file store otherwise. Run with TEST_DATABASE_URL= to
// force the file store.
var wiped = map[string]bool{}

func testStore(t *testing.T, dataFile string) Store {
	t.Helper()
	loadDotEnv(".env")
	url := os.Getenv("TEST_DATABASE_URL")
	if url == "" {
		st, err := OpenStore(dataFile)
		if err != nil {
			t.Fatal(err)
		}
		return st
	}
	pg, err := OpenPG(url)
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(pg.Close)
	// A new test starts empty; a second server in the same test is a "restart".
	if key := t.Name() + "|" + dataFile; dataFile == "" || !wiped[key] {
		wiped[key] = true
		if _, err := pg.pool.Exec(context.Background(), `TRUNCATE learners, accounts, sessions, mini_quizzes, done, solves, solutions, votes, lesson_completions, xp_events, streak_freezes_used, learner_badges, tutor_usage, tutor_totals, practice_submissions, practice_progress, course_progress, course_attempts, course_exam_sessions, submission_reviews, announcements, admin_log, content_versions, content_translations`); err != nil {
			t.Fatal(err)
		}
	}
	return pg
}

func newTestServer(t *testing.T, dataFile string) *httptest.Server {
	t.Helper()
	rm, err := loadRoadmap()
	if err != nil {
		t.Fatal(err)
	}
	st := testStore(t, dataFile)
	chs, err := loadChallenges()
	if err != nil {
		t.Fatal(err)
	}
	api, err := NewAPI(rm, chs, st)
	if err != nil {
		t.Fatal(err)
	}
	srv := httptest.NewServer(api.Routes())
	t.Cleanup(srv.Close)
	return srv
}

func do(t *testing.T, method, url, body string) (int, map[string]any) {
	t.Helper()
	req, _ := http.NewRequest(method, url, strings.NewReader(body))
	res, err := http.DefaultClient.Do(req)
	if err != nil {
		t.Fatal(err)
	}
	defer res.Body.Close()
	var out map[string]any
	_ = json.NewDecoder(res.Body).Decode(&out)
	return res.StatusCode, out
}

func TestRoadmapLoads(t *testing.T) {
	srv := newTestServer(t, "")
	code, body := do(t, "GET", srv.URL+"/api/roadmap", "")
	if code != 200 {
		t.Fatalf("status %d", code)
	}
	stages := body["stages"].([]any)
	if len(stages) != 6 {
		t.Fatalf("want 6 stages, got %d", len(stages))
	}
	// Every topic is a complete tutorial page.
	rm, _ := loadRoadmap()
	for _, s := range rm.Stages {
		for _, tp := range s.Topics {
			q := tp.Quiz
			if len(tp.Body) == 0 || tp.Example.Code == "" || q.Question == "" ||
				len(q.Options) < 2 || q.Answer < 0 || q.Answer >= len(q.Options) ||
				len(tp.Sections) < 2 || len(tp.Points) < 3 || len(tp.Mistakes) < 2 {
				t.Errorf("%s / %q: incomplete tutorial page", s.ID, tp.Title)
			}
		}
		l := s.Lesson
		if l.Goal == "" || len(l.Explain) == 0 || l.Expected == "" || len(l.Troubleshoot) == 0 {
			t.Errorf("%s: lesson %q is missing its goal, explanation, expected output or troubleshooting", s.ID, l.Title)
		}
	}
	// Every lesson either runs in the browser or says why it cannot.
	for _, s := range stages {
		l := s.(map[string]any)["lesson"].(map[string]any)
		if l["runnable"] != true && l["runNote"] == nil {
			t.Errorf("lesson %q is not runnable and has no runNote", l["title"])
		}
	}
}

const learner = "/api/learners/test-learner-1"

func TestProgressFlow(t *testing.T) {
	file := filepath.Join(t.TempDir(), "progress.json")
	srv := newTestServer(t, file)

	if code, b := do(t, "GET", srv.URL+learner, ""); code != 200 || b["track"] != "app" {
		t.Fatalf("defaults: %d %v", code, b)
	}
	if code, _ := do(t, "PUT", srv.URL+learner+"/done/found-0", `{"done":true}`); code != 200 {
		t.Fatalf("set done: %d", code)
	}
	if code, _ := do(t, "PUT", srv.URL+learner+"/done/found-L", `{"done":true}`); code != 200 {
		t.Fatalf("set lesson done: %d", code)
	}
	if code, b := do(t, "PATCH", srv.URL+learner, `{"track":"mle","hoursPerWeek":12}`); code != 200 || b["track"] != "mle" {
		t.Fatalf("patch: %d %v", code, b)
	}

	// A fresh server on the same file sees the saved progress.
	srv2 := newTestServer(t, file)
	_, b := do(t, "GET", srv2.URL+learner, "")
	done := b["done"].(map[string]any)
	if done["found-0"] != true || done["found-L"] != true || b["hoursPerWeek"].(float64) != 12 {
		t.Fatalf("not persisted: %v", b)
	}
	_, stats := do(t, "GET", srv2.URL+"/api/stats", "")
	if stats["learners"].(float64) != 1 || stats["lessonsDone"].(map[string]any)["found"].(float64) != 1 {
		t.Fatalf("stats: %v", stats)
	}

	if code, b := do(t, "DELETE", srv2.URL+learner+"/done", ""); code != 200 || len(b["done"].(map[string]any)) != 0 {
		t.Fatalf("reset: %d %v", code, b)
	}
}

func TestValidation(t *testing.T) {
	srv := newTestServer(t, "")
	cases := []struct {
		method, path, body string
		want               int
	}{
		{"GET", "/api/learners/bad!", "", 400},
		{"PUT", learner + "/done/nope-9", `{"done":true}`, 404},
		{"PUT", learner + "/done/found-0", `not json`, 400},
		{"PATCH", learner, `{"track":"pirate"}`, 400},
		{"PATCH", learner, `{"hoursPerWeek":0}`, 400},
		{"PATCH", learner, `{"color":"red"}`, 400},
	}
	for _, c := range cases {
		if code, _ := do(t, c.method, srv.URL+c.path, c.body); code != c.want {
			t.Errorf("%s %s: got %d want %d", c.method, c.path, code, c.want)
		}
	}
}
