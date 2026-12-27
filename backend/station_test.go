package main

import (
	"encoding/json"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"strings"
	"testing"
)

func TestStationSystem(t *testing.T) {
	sys, ok := stationSystem("error", "print(x)", "NameError: name 'x' is not defined")
	if !ok || !strings.Contains(sys, "<learner_code>\nprint(x)\n</learner_code>") || !strings.Contains(sys, "NameError") {
		t.Fatalf("error prompt: %v %q", ok, sys)
	}
	if hw, _ := stationSystem("homework", "", ""); !strings.Contains(hw, "Never write the finished solution") || strings.Contains(hw, "\n<learner_code>") {
		t.Error("homework prompt")
	}
	if long, _ := stationSystem("ask", strings.Repeat("က", stationMaxCode), ""); !strings.Contains(long, "[cut]") || strings.Contains(long, "\ufffd") {
		t.Error("long code should be cut between letters")
	}
	if _, ok := stationSystem("poem", "", ""); ok {
		t.Error("unknown mode")
	}
}

func TestStationAssistantEndpoint(t *testing.T) {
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
	fake := &fakeTutor{}
	api.tutor = fake
	srv := httptest.NewServer(api.Routes())
	defer srv.Close()
	ask := func(body string) (int, string) {
		res, err := http.Post(srv.URL+"/api/academy/assistant", "application/json", strings.NewReader(body))
		if err != nil {
			t.Fatal(err)
		}
		defer res.Body.Close()
		b, _ := io.ReadAll(res.Body)
		return res.StatusCode, string(b)
	}
	if code, body := ask(`{"learner":"station-learner","mode":"homework","messages":[{"role":"user","text":"help"}]}`); code != 200 || !strings.Contains(body, `"left":29`) || !strings.Contains(fake.system, "homework") {
		t.Errorf("ask: %d %s", code, body)
	}
	for _, bad := range []string{
		`{"learner":"station-learner","mode":"poem","messages":[{"role":"user","text":"hi"}]}`,
		`{"learner":"station-learner","mode":"ask","messages":[]}`,
		`{"learner":"no spaces allowed","mode":"ask","messages":[{"role":"user","text":"hi"}]}`,
	} {
		if code, _ := ask(bad); code != http.StatusBadRequest {
			t.Errorf("%s: %d", bad, code)
		}
	}
}

func TestQuickQuestions(t *testing.T) {
	raw, err := os.ReadFile("data/course/python.json")
	if err != nil {
		t.Fatal(err)
	}
	var f pyFile
	if err := json.Unmarshal(raw, &f); err != nil {
		t.Fatal(err)
	}
	pc, err := parsePyCourse(&f)
	if err != nil {
		t.Fatal(err)
	}
	for _, m := range pc.Modules {
		qs := pc.quickQuestions(m.ID, 5, "2026-01-01")
		if len(qs) != 5 {
			t.Fatalf("%s: %d questions", m.ID, len(qs))
		}
		again := pc.quickQuestions(m.ID, 5, "2026-01-01")
		for i, q := range qs {
			if q.Answer < 0 || q.Answer >= len(q.Options) || q.ID != again[i].ID {
				t.Errorf("%s: bad or unstable question %s", m.ID, q.ID)
			}
		}
	}
}
