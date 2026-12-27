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

func TestPracticeFlow(t *testing.T) {
	loadDotEnv(".env")
	if os.Getenv("TEST_DATABASE_URL") == "" {
		t.Skip("TEST_DATABASE_URL not set")
	}
	runner := newDockerRunner()
	if runner == nil {
		t.Skip("no Docker sandbox image")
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
	api.practice, api.runner = bank, runner
	fake := &fakeTutor{}
	api.tutor = fake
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
	me := "practice-learner-1"
	q := "?learner=" + me + "&tz=UTC"
	code := func(s string) string {
		b, _ := json.Marshal(map[string]string{"learner": me, "tz": "UTC", "code": s})
		return string(b)
	}

	// The advanced missions are locked until two Functions challenges are solved.
	if st, m, _ := call("GET", "/api/practice/challenges/dot-product"+q, ""); st != 403 || m["mission"].(map[string]any)["locked"] != true {
		t.Fatalf("a locked mission opened: %d %v", st, m)
	}
	if st, _, _ := call("POST", "/api/practice/challenges/dot-product/submit", code(bank.byID["dot-product"].Solution)); st != 403 {
		t.Fatalf("a locked challenge ran: %d", st)
	}
	mark := func(cid string) {
		ch := bank.byID[cid]
		if err := pg.PracticeOpen(me, ch); err != nil {
			t.Fatal(err)
		}
		if _, err := pg.pool.Exec(t.Context(), `INSERT INTO practice_submissions (learner_id, challenge_id, mode, code, ok, passed, total, ms, day) VALUES ($1, $2, 'run', 'x', false, 0, 1, 1, '2020-01-01')`, me, cid); err != nil {
			t.Fatal(err)
		}
	}
	mark("dot-product") // started before missions could be locked: stays open
	mark("relu")

	st, list, raw := call("GET", "/api/practice"+q, "")
	if st != 200 || len(list["challenges"].([]any)) != 36 || strings.Contains(raw, "testsCode") || strings.Contains(raw, "solution") {
		t.Fatalf("list: %d %.300s", st, raw)
	}
	st, _, raw = call("GET", "/api/practice/challenges/dot-product"+q, "")
	if st != 200 || strings.Contains(raw, "solution") || strings.Contains(raw, "testsCode") || strings.Contains(raw, "hidden=True") {
		t.Fatalf("challenge leaks server-only fields: %.400s", raw)
	}
	dot := bank.byID["dot-product"]

	// Run uses the sample tests only and earns nothing.
	st, run, _ := call("POST", "/api/practice/challenges/dot-product/run", code(dot.Starter))
	if st != 200 || run["ok"] != false || run["mode"] != "run" || run["total"].(float64) != 2 {
		t.Fatalf("run starter: %v", run)
	}
	// A wrong submission: hidden failures don't show expected values.
	wrong := "def dot(u, v):\n    return sum(a * b for a, b in zip(u, v))\n"
	st, sub, raw := call("POST", "/api/practice/challenges/dot-product/submit", code(wrong))
	if st != 200 || sub["ok"] != false || !strings.Contains(raw, "this hidden test failed") || strings.Contains(raw, "expected ValueError") {
		t.Fatalf("wrong submit: %.500s", raw)
	}
	st, sub, _ = call("POST", "/api/practice/challenges/dot-product/submit", code(dot.Solution))
	p := sub["practice"].(map[string]any)
	if st != 200 || sub["ok"] != true || p["solvedNow"] != true || p["xp"].(float64) != 10 {
		t.Fatalf("solve: %v", sub)
	}
	_, sub, _ = call("POST", "/api/practice/challenges/dot-product/submit", code(dot.Solution))
	if p := sub["practice"].(map[string]any); p["solvedNow"] != false || p["xp"].(float64) != 0 {
		t.Fatalf("second solve paid again: %v", p)
	}
	// A medium solve completes the weekly "medium" mission once.
	cos := bank.byID["cosine-similarity"]
	_, sub, _ = call("POST", "/api/practice/challenges/cosine-similarity/submit", code(cos.Solution))
	ms, _ := sub["practice"].(map[string]any)["missions"].([]any)
	if len(ms) != 1 || ms[0].(map[string]any)["id"] != "medium" {
		t.Fatalf("missions: %v", sub["practice"])
	}
	// Infinite loops are stopped.
	_, run, _ = call("POST", "/api/practice/challenges/relu/run", code("while True:\n    pass\n"))
	if !strings.Contains(run["result"].(map[string]any)["error"].(string), "Time limit") {
		t.Fatalf("loop: %v", run)
	}

	_, prog, _ := call("GET", "/api/practice/progress"+q, "")
	s := prog["stats"].(map[string]any)
	solved := s["solved"].(map[string]any)
	if solved["total"].(float64) != 2 || solved["easy"].(float64) != 1 || s["submits"].(float64) != 4 || s["streak"].(float64) != 1 {
		t.Fatalf("progress: %v", s)
	}
	_, hist, _ := call("GET", "/api/practice/challenges/dot-product/submissions"+q, "")
	if n := len(hist["submissions"].([]any)); n != 5 {
		t.Fatalf("history: %d", n)
	}

	// The coding assistant sees the challenge, the reference solution, the code and the last run.
	body, _ := json.Marshal(map[string]any{"learner": me, "code": "def relu(xs): return xs", "messages": []TutorMsg{{Role: "user", Text: "Review my code"}}})
	st, _, raw = call("POST", "/api/practice/challenges/relu/assistant", string(body))
	if st != 200 || !strings.Contains(raw, `"done":true`) {
		t.Fatalf("assistant: %d %s", st, raw)
	}
	for _, want := range []string{"Never write a complete solution", bank.byID["relu"].Solution, "def relu(xs): return xs", "<status>unsolved", "Time limit"} {
		if !strings.Contains(fake.system, want) {
			t.Errorf("assistant prompt lacks %q", want)
		}
	}
}
