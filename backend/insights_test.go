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

func TestProjectsAndInsights(t *testing.T) {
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
	if api.projects, err = loadProjects(); err != nil {
		t.Fatal(err)
	}
	srv := httptest.NewServer(api.Routes())
	defer srv.Close()
	call := func(method, path, body string) (int, map[string]any, string) {
		req, _ := http.NewRequest(method, srv.URL+path, strings.NewReader(body))
		res, err := http.DefaultClient.Do(req)
		if err != nil {
			t.Fatal(err)
		}
		defer res.Body.Close()
		b, _ := io.ReadAll(res.Body)
		var m map[string]any
		_ = json.Unmarshal(b, &m)
		return res.StatusCode, m, string(b)
	}
	q := "?learner=insights-learner-1&tz=UTC"

	st, list, raw := call("GET", "/api/projects"+q, "")
	if st != 200 || len(list["projects"].([]any)) != 6 || strings.Contains(raw, "testsCode") || strings.Contains(raw, `"solution"`) {
		t.Fatalf("projects: %d %.300s", st, raw)
	}
	// A project opens like any other challenge, with its neighbours in order.
	st, one, raw := call("GET", "/api/practice/challenges/pj-digits"+q, "")
	near, _ := one["siblings"].([]any)
	if st != 200 || len(near) != 6 || near[0].(map[string]any)["id"] != "pj-automation" || strings.Contains(raw, "testsCode") {
		t.Fatalf("project page: %d, %d neighbours, %.300s", st, len(near), raw)
	}
	if st, _, _ = call("GET", "/api/practice/challenges/pj-none"+q, ""); st != 404 {
		t.Fatalf("unknown project: %d", st)
	}

	// A lesson that went badly is listed for review, and the first tip is to repeat it.
	st, _, raw = call("POST", "/api/academy/lessons/u1-l1/complete", `{"learner":"insights-learner-1","tz":"UTC","correct":4,"total":8}`)
	if st != 200 {
		t.Fatalf("complete: %d %s", st, raw)
	}
	st, in, raw := call("GET", "/api/academy/insights"+q, "")
	weak, _ := in["weak"].([]any)
	tips, _ := in["recommend"].([]any)
	if st != 200 || len(weak) != 1 || len(tips) == 0 || tips[0].(map[string]any)["to"] != "/lesson/u1-l1" {
		t.Fatalf("insights: %d %s", st, raw)
	}
	if st, _, _ = call("GET", "/api/academy/insights?learner=x", ""); st != 400 {
		t.Fatalf("bad learner: %d", st)
	}
}
