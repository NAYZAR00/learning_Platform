package main

import (
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/http/cookiejar"
	"net/http/httptest"
	"os"
	"strings"
	"testing"
)

type browser struct {
	t   *testing.T
	url string
	c   *http.Client
}

func newBrowser(t *testing.T, url string) browser {
	jar, _ := cookiejar.New(nil)
	return browser{t, url, &http.Client{Jar: jar}}
}

func (b browser) do(method, path, body string) (int, map[string]any) {
	b.t.Helper()
	req, _ := http.NewRequest(method, b.url+path, strings.NewReader(body))
	res, err := b.c.Do(req)
	if err != nil {
		b.t.Fatal(err)
	}
	defer res.Body.Close()
	raw, _ := io.ReadAll(res.Body)
	var m map[string]any
	_ = json.Unmarshal(raw, &m)
	return res.StatusCode, m
}

func accountServer(t *testing.T) (*API, string) {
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
	var err error
	if api.py, err = loadPyCourse(pg, true); err != nil {
		t.Fatal(err)
	}
	srv := httptest.NewServer(api.guard(api.Routes()))
	t.Cleanup(srv.Close)
	return api, srv.URL
}

func TestAccounts(t *testing.T) {
	api, url := accountServer(t)
	mine, other := newBrowser(t, url), newBrowser(t, url)
	const id, pw = "account-learner-1", "a long test phrase"
	want := func(what string, got, code int) {
		t.Helper()
		if got != code {
			t.Errorf("%s: %d, want %d", what, got, code)
		}
	}
	in := func(user, pass string) string { return fmt.Sprintf(`{"username":%q,"password":%q}`, user, pass) }
	up := func(user, pass, learner string) string {
		return fmt.Sprintf(`{"username":%q,"password":%q,"learner":%q}`, user, pass, learner)
	}
	lesson := "/api/academy/lessons/u1-l1/complete"
	done := `{"learner":"` + id + `","tz":"UTC","correct":3,"total":3}`

	code, _ := mine.do("POST", lesson, done)
	want("a guest's lesson", code, 200)
	code, _ = mine.do("POST", "/api/auth/signup", up("ada", "short", id))
	want("short password", code, 400)
	code, _ = mine.do("POST", "/api/auth/signup", up("a b", pw, id))
	want("bad username", code, 400)
	code, m := mine.do("POST", "/api/auth/signup", up("Ada", pw, id))
	want("sign up", code, 200)
	if m["learner"] != id {
		t.Errorf("signed up as %v", m)
	}
	code, _ = other.do("POST", "/api/auth/signup", up("ada", pw, "account-learner-2"))
	want("taken username", code, 409)

	// Nobody else can read or change the progress, by any way of naming it.
	for _, c := range [][3]string{
		{"GET", "/api/academy/me?learner=" + id, ""}, {"GET", "/api/learners/" + id, ""}, {"PATCH", "/api/learners/" + id, `{"nickname":"Eve"}`},
		{"POST", lesson, done}, {"POST", lesson, strings.Replace(done, "learner", "LEARNER", 1)}, {"POST", "/api/auth/signup", up("eve", pw, id)},
		{"GET", "/api/academy/notifications?learner=" + id, ""},
	} {
		code, _ = other.do(c[0], c[1], c[2])
		want("stranger "+c[0]+" "+c[1], code, 401)
	}
	code, m = mine.do("GET", "/api/academy/me?learner="+id, "")
	want("owner", code, 200)
	if m["lessonsDone"] != 1.0 {
		t.Errorf("progress lost at sign-up: %v lessons", m["lessonsDone"])
	}

	// Another device signs in and gets the same progress.
	code, _ = other.do("POST", "/api/auth/signin", in("ada", "wrong password"))
	want("wrong password", code, 403)
	code, _ = other.do("POST", "/api/auth/signin", in("nobody", pw))
	want("unknown username", code, 403)
	code, m = other.do("POST", "/api/auth/signin", in(" ADA ", pw))
	want("sign in", code, 200)
	if m["learner"] != id {
		t.Errorf("signed in as %v", m)
	}
	code, _ = other.do("GET", "/api/academy/me?learner="+id, "")
	want("second device", code, 200)

	// A new password signs the other device out.
	code, _ = mine.do("POST", "/api/auth/password", `{"current":"nope nope","next":"another test phrase"}`)
	want("change with a wrong password", code, 403)
	code, _ = mine.do("POST", "/api/auth/password", `{"current":"`+pw+`","next":"another test phrase"}`)
	want("change password", code, 200)
	code, _ = other.do("GET", "/api/academy/me?learner="+id, "")
	want("second device after the change", code, 401)
	code, _ = mine.do("GET", "/api/academy/me?learner="+id, "")
	want("first device after the change", code, 200)
	code, _ = mine.do("POST", "/api/auth/signout", "")
	want("sign out", code, 200)
	code, _ = mine.do("GET", "/api/academy/me?learner="+id, "")
	want("after signing out", code, 401)

	// Guessing stops working after a few tries, even with the right password.
	for range 8 {
		other.do("POST", "/api/auth/signin", in("ada", "guess guess"))
	}
	code, _ = other.do("POST", "/api/auth/signin", in("ada", "another test phrase"))
	want("after many guesses", code, 429)

	var stored string
	if err := api.pg.pool.QueryRow(t.Context(), `SELECT password FROM accounts`).Scan(&stored); err != nil || strings.Contains(stored, "test phrase") || !strings.HasPrefix(stored, "pbkdf2-sha256$600000$") {
		t.Errorf("stored password: %q %v", stored, err)
	}
}

func TestMiniQuizAndNotifications(t *testing.T) {
	_, url := accountServer(t)
	b := newBrowser(t, url)
	const id = "quiz-learner-1"
	code, q := b.do("GET", "/api/academy/miniquiz?learner="+id, "")
	qs, _ := q["questions"].([]any)
	if code != 200 || len(qs) != miniQuizSize || q["done"] != false || q["number"].(float64) > 2 {
		t.Fatalf("mini quiz: %d, %d questions, module %v, done %v", code, len(qs), q["number"], q["done"])
	}
	var answers []int
	for _, x := range qs {
		answers = append(answers, int(x.(map[string]any)["answer"].(float64)))
	}
	answers[0]++ // one wrong
	a, _ := json.Marshal(answers)
	body := fmt.Sprintf(`{"learner":%q,"tz":"UTC","module":%q,"answers":%s}`, id, q["module"], a)
	code, m := b.do("POST", "/api/academy/miniquiz", body)
	if code != 200 || m["score"] != 2.0 {
		t.Fatalf("finish: %d %v", code, m)
	}
	// 2 right answers and the quiz mission.
	if xp := m["earned"].(map[string]any)["xp"]; xp != float64(2*XPExercise+XPMission) {
		t.Errorf("earned %v XP", xp)
	}
	_, m = b.do("POST", "/api/academy/miniquiz", body)
	if xp := m["earned"].(map[string]any)["xp"]; xp != 0.0 {
		t.Errorf("the second time earned %v XP", xp)
	}
	code, _ = b.do("POST", "/api/academy/miniquiz", fmt.Sprintf(`{"learner":%q,"module":%q,"answers":[1]}`, id, q["module"]))
	if code != 400 {
		t.Errorf("missing answers: %d", code)
	}

	unread := func() (n int, kinds map[string]bool) {
		_, m := b.do("GET", "/api/academy/notifications?learner="+id, "")
		kinds = map[string]bool{}
		for _, x := range m["items"].([]any) {
			it := x.(map[string]any)
			kinds[it["kind"].(string)] = true
			if it["unread"] == true {
				n++
			}
		}
		return
	}
	if n, kinds := unread(); n == 0 || !kinds["mission"] || !kinds["badge"] {
		t.Errorf("notifications after a mission: %d unread, %v", n, kinds)
	}
	b.do("POST", "/api/academy/notifications/read", `{"learner":"`+id+`"}`)
	if n, kinds := unread(); n != 0 || len(kinds) == 0 {
		t.Errorf("after reading: %d unread, %v", n, kinds)
	}
}
