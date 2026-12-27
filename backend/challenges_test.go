package main

import (
	"encoding/json"
	"net/http"
	"path/filepath"
	"strings"
	"testing"
)

// doAny is like do but decodes any JSON shape.
func doAny(t *testing.T, method, url, body string) (int, any) {
	t.Helper()
	req, _ := http.NewRequest(method, url, strings.NewReader(body))
	res, err := http.DefaultClient.Do(req)
	if err != nil {
		t.Fatal(err)
	}
	defer res.Body.Close()
	var out any
	_ = json.NewDecoder(res.Body).Decode(&out)
	return res.StatusCode, out
}

func TestChallengesLoad(t *testing.T) {
	srv := newTestServer(t, "")
	code, body := doAny(t, "GET", srv.URL+"/api/challenges", "")
	list := body.([]any)
	if code != 200 || len(list) < 12 {
		t.Fatalf("want at least 12 challenges, got %d (status %d)", len(list), code)
	}
	code, c := do(t, "GET", srv.URL+"/api/challenges/softmax", "")
	if code != 200 || c["points"].(float64) != 4 || !strings.Contains(c["tests"].(string), "check(") {
		t.Fatalf("challenge detail: %d %v", code, c)
	}
	if code, _ := do(t, "GET", srv.URL+"/api/challenges/nope", ""); code != 404 {
		t.Fatalf("unknown challenge: %d", code)
	}
}

func TestRanks(t *testing.T) {
	cases := []struct {
		points int
		name   string
		next   int
	}{{0, "Newcomer", 4}, {3, "Newcomer", 4}, {4, "Apprentice", 16}, {70, "Expert", 120}, {500, "Master", 0}}
	for _, c := range cases {
		if n, next := rankFor(c.points); n != c.name || next != c.next {
			t.Errorf("rankFor(%d) = %s, %d; want %s, %d", c.points, n, next, c.name, c.next)
		}
	}
}

func TestSolveVoteLeaderboard(t *testing.T) {
	file := filepath.Join(t.TempDir(), "progress.json")
	srv := newTestServer(t, file)
	alice, bob := "/api/learners/alice-0001", "/api/learners/bob-00002"

	if code, _ := do(t, "PATCH", srv.URL+alice, `{"nickname":"Alice"}`); code != 200 {
		t.Fatalf("nickname: %d", code)
	}
	if code, _ := do(t, "PATCH", srv.URL+bob, `{"nickname":"<script>"}`); code != 400 {
		t.Fatalf("bad nickname accepted: %d", code)
	}

	// Solutions stay hidden until you solve the challenge.
	if code, _ := doAny(t, "GET", srv.URL+"/api/challenges/softmax/solutions?learner=alice-0001", ""); code != 403 {
		t.Fatalf("solutions before solving: %d", code)
	}

	_, l := do(t, "POST", srv.URL+alice+"/solves/softmax", `{"code":"def softmax(z): pass"}`)
	if l["points"].(float64) != 4 || l["rank"] != "Apprentice" {
		t.Fatalf("after first solve: %v", l)
	}
	// Solving again does not add points.
	_, l = do(t, "POST", srv.URL+alice+"/solves/softmax", `{"code":"def softmax(z): return z"}`)
	if l["points"].(float64) != 4 {
		t.Fatalf("points counted twice: %v", l["points"])
	}
	do(t, "POST", srv.URL+alice+"/solves/attention", `{"code":"x = 1"}`) // +16
	do(t, "POST", srv.URL+bob+"/solves/softmax", `{"code":"y = 2"}`)
	if code, _ := do(t, "POST", srv.URL+bob+"/solves/softmax", `{"code":"   "}`); code != 400 {
		t.Fatalf("empty code accepted: %d", code)
	}

	// Bob sees both solutions; Alice's latest code replaced her first.
	_, body := doAny(t, "GET", srv.URL+"/api/challenges/softmax/solutions?learner=bob-00002", "")
	sols := body.([]any)
	if len(sols) != 2 {
		t.Fatalf("want 2 solutions, got %d", len(sols))
	}
	var aliceSol map[string]any
	for _, s := range sols {
		m := s.(map[string]any)
		if _, leaked := m["learner"]; leaked {
			t.Fatal("solution exposes the learner id")
		}
		if m["nickname"] == "Alice" {
			aliceSol = m
		}
	}
	if aliceSol == nil || aliceSol["code"] != "def softmax(z): return z" {
		t.Fatalf("alice's solution: %v", aliceSol)
	}

	voteURL := srv.URL + "/api/challenges/softmax/solutions/" + aliceSol["id"].(string) + "/vote"
	if code, _ := do(t, "PUT", voteURL, `{"learner":"alice-0001","up":true}`); code != 400 {
		t.Fatalf("own vote allowed: %d", code)
	}
	if code, _ := do(t, "PUT", voteURL, `{"learner":"carol-0003","up":true}`); code != 403 {
		t.Fatalf("vote without solving allowed: %d", code)
	}
	if code, _ := do(t, "PUT", voteURL, `{"learner":"bob-00002","up":true}`); code != 200 {
		t.Fatalf("vote: %d", code)
	}

	// A restarted server keeps solves, solutions and votes.
	srv2 := newTestServer(t, file)
	_, body = doAny(t, "GET", srv2.URL+"/api/challenges/softmax/solutions?learner=bob-00002", "")
	top := body.([]any)[0].(map[string]any)
	if top["nickname"] != "Alice" || top["votes"].(float64) != 1 || top["votedByMe"] != true {
		t.Fatalf("after restart, top solution: %v", top)
	}

	_, lb := do(t, "GET", srv2.URL+"/api/leaderboard?learner=bob-00002", "")
	rows := lb["top"].([]any)
	first, second := rows[0].(map[string]any), rows[1].(map[string]any)
	if first["nickname"] != "Alice" || first["points"].(float64) != 20 || second["nickname"] != "Anonymous learner" {
		t.Fatalf("leaderboard: %v", rows)
	}
	if me := lb["me"].(map[string]any); me["position"].(float64) != 2 || me["me"] != true {
		t.Fatalf("my row: %v", me)
	}
}
