package main

import (
	"context"
	"errors"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"strings"
	"testing"
)

type fakeTutor struct {
	system string
	msgs   []TutorMsg
	err    error
}

func (f *fakeTutor) Stream(_ context.Context, system string, msgs []TutorMsg, emit func(string)) error {
	f.system, f.msgs = system, msgs
	emit("Look at ")
	emit("line 2.")
	return f.err
}

func TestTutorSystem(t *testing.T) {
	c, err := loadCourse()
	if err != nil {
		t.Fatal(err)
	}
	s, _ := c.Screen("u2-l2")
	last := len(s.Exercises) - 1
	sys, ok := tutorSystem(c, "u2-l2", last, "my code")
	if !ok {
		t.Fatal("no system prompt")
	}
	sol := c.Content["u2-l2"].Exercises[last].Solution
	for _, want := range []string{"Never give the answer", s.Exercises[last].Prompt, "Model solution", sol, "<learner_attempt>\nmy code"} {
		if !strings.Contains(sys, want) {
			t.Errorf("system prompt lacks %q", want)
		}
	}
	intro, _ := tutorSystem(c, "u2-l2", -1, "")
	if !strings.Contains(intro, "introduction") || strings.Contains(intro, "Model solution") {
		t.Error("intro prompt should have no exercise")
	}
	if _, ok := tutorSystem(c, "nope", 0, ""); ok {
		t.Error("unknown lesson")
	}
}

func TestTutorEndpoint(t *testing.T) {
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

	ask := func(lesson, body string) (int, string) {
		res, err := http.Post(srv.URL+"/api/academy/lessons/"+lesson+"/tutor", "application/json", strings.NewReader(body))
		if err != nil {
			t.Fatal(err)
		}
		defer res.Body.Close()
		b, _ := io.ReadAll(res.Body)
		return res.StatusCode, string(b)
	}
	q := `{"learner":"tutor-learner-1","exercise":0,"attempt":"x = 1","messages":[{"role":"user","text":"help"}]}`
	code, body := ask("u1-l1", q)
	if code != 200 || !strings.Contains(body, `data: {"text":"Look at "}`) || !strings.Contains(body, `"done":true,"left":29`) {
		t.Fatalf("ask: %d %s", code, body)
	}
	if !strings.Contains(fake.system, "<learner_attempt>\nx = 1") || len(fake.msgs) != 1 {
		t.Errorf("tutor got %q / %v", fake.system, fake.msgs)
	}
	// Myanmar: 1,500 letters are 4,500 bytes, but still under the 2,000-character limit.
	my := `{"learner":"tutor-learner-2","exercise":0,"lang":"my","messages":[{"role":"user","text":"` + strings.Repeat("က", 1500) + `"}]}`
	if code, body := ask("u1-l1", my); code != 200 || !strings.Contains(fake.system, "Reply in clear, natural, polite Myanmar") {
		t.Errorf("Myanmar question: %d %s", code, body)
	}
	if !nicknameRe.MatchString("မောင်မောင်") {
		t.Error("Myanmar names should be allowed")
	}
	if code, _ := ask("u1-l2", q); code != http.StatusForbidden {
		t.Errorf("locked lesson: %d", code)
	}
	if code, _ := ask("u1-l1", `{"learner":"tutor-learner-1","messages":[{"role":"tutor","text":"hi"}]}`); code != http.StatusBadRequest {
		t.Errorf("last message from tutor: %d", code)
	}
	if code, _ := ask("u1-l1", `{"learner":"tutor-learner-1","messages":[{"role":"user","text":"a"},{"role":"user","text":"b"}]}`); code != http.StatusBadRequest {
		t.Errorf("not alternating: %d", code)
	}
	fake.err = errTutorRefused
	if _, body := ask("u1-l1", q); !strings.Contains(body, `"discard":true`) {
		t.Errorf("refusal: %s", body)
	}
	fake.err = errors.New("network down")
	if _, body := ask("u1-l1", q); !strings.Contains(body, `"left":28`) {
		t.Errorf("failed reply should be refunded: %s", body)
	}
	fake.err = nil
	for i := 0; i < TutorDailyLimit-2; i++ {
		ask("u1-l1", q)
	}
	code, body = ask("u1-l1", q)
	if code != http.StatusTooManyRequests || !strings.Contains(body, `"left":0`) {
		t.Errorf("over the limit: %d %s", code, body)
	}
	res, _ := http.Get(srv.URL + "/api/academy/tutor?learner=tutor-learner-1")
	b, _ := io.ReadAll(res.Body)
	res.Body.Close()
	if !strings.Contains(string(b), `"left":0`) || !strings.Contains(string(b), `"available":true`) {
		t.Errorf("status: %s", b)
	}
}
