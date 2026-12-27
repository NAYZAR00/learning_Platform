package main

import (
	"context"
	"errors"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"
)

func TestSameSite(t *testing.T) {
	h := sameSite(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {}))
	for _, c := range []struct {
		name, method string
		headers      map[string]string
		want         int
	}{
		{"own page", "POST", map[string]string{"Sec-Fetch-Site": "same-origin", "Origin": "http://localhost:8080"}, 200},
		{"own page by Wi-Fi address", "POST", map[string]string{"Origin": "http://localhost:8080"}, 200},
		{"no browser", "POST", nil, 200},
		{"other website", "POST", map[string]string{"Sec-Fetch-Site": "cross-site", "Origin": "https://evil.example"}, 403},
		{"other program on this computer", "POST", map[string]string{"Sec-Fetch-Site": "same-site", "Origin": "http://localhost:5173"}, 403},
		{"other website, older browser", "POST", map[string]string{"Origin": "https://evil.example"}, 403},
		{"link from another website", "GET", map[string]string{"Sec-Fetch-Site": "cross-site"}, 200},
	} {
		r := httptest.NewRequest(c.method, "http://localhost:8080/api/academy/assistant", nil)
		for k, v := range c.headers {
			r.Header.Set(k, v)
		}
		w := httptest.NewRecorder()
		h.ServeHTTP(w, r)
		if w.Code != c.want {
			t.Errorf("%s: %d, want %d", c.name, w.Code, c.want)
		}
	}
}

func TestLoopback(t *testing.T) {
	for addr, want := range map[string]bool{"127.0.0.1:8080": true, "localhost:8080": true, "[::1]:8080": true, ":8080": false, "0.0.0.0:8080": false, "192.168.1.5:8080": false} {
		if loopback(addr) != want {
			t.Errorf("loopback(%q) should be %v", addr, want)
		}
	}
}

func TestSPA(t *testing.T) {
	dir := t.TempDir()
	os.Mkdir(filepath.Join(dir, "assets"), 0o755)
	os.WriteFile(filepath.Join(dir, "index.html"), []byte("<html>home"), 0o644)
	os.WriteFile(filepath.Join(dir, "assets", "app-1.js"), []byte("let a"), 0o644)
	h := spa(dir)
	for path, want := range map[string]struct {
		code int
		body string
	}{
		"/":                {200, "<html>home"},
		"/course/m/m01":    {200, "<html>home"},
		"/assets/app-1.js": {200, "let a"},
		"/assets/app-0.js": {404, "not found"},
		"/assets/":         {404, "not found"},
	} {
		w := httptest.NewRecorder()
		h.ServeHTTP(w, httptest.NewRequest("GET", path, nil))
		if w.Code != want.code || !strings.Contains(w.Body.String(), want.body) {
			t.Errorf("%s: %d %q", path, w.Code, w.Body)
		}
	}
}

// waitingTutor starts a reply and then waits until the learner leaves.
type waitingTutor struct{ ended chan struct{} }

func (f waitingTutor) Stream(ctx context.Context, _ string, _ []TutorMsg, emit func(string)) error {
	defer close(f.ended)
	emit("Look at ")
	<-ctx.Done()
	return ctx.Err()
}

func TestTutorSpendingLimits(t *testing.T) {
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
	api.tutorServerLimit = 4
	srv := httptest.NewServer(api.Routes())
	defer srv.Close()
	ask := func(learner, tz string) (int, map[string]any) {
		return do(t, "POST", srv.URL+"/api/academy/assistant", `{"learner":"`+learner+`","tz":"`+tz+`","mode":"ask","messages":[{"role":"user","text":"hi"}]}`)
	}
	left := func(learner, tz string) float64 {
		_, m := do(t, "GET", srv.URL+"/api/academy/tutor?learner="+learner+"&tz="+tz, "")
		return m["left"].(float64)
	}

	// Leaving in the middle of a reply still uses up the message.
	wait := waitingTutor{make(chan struct{})}
	api.tutor = wait
	cx, stop := context.WithCancel(context.Background())
	req, _ := http.NewRequestWithContext(cx, "POST", srv.URL+"/api/academy/assistant", strings.NewReader(`{"learner":"limit-learner-1","mode":"ask","messages":[{"role":"user","text":"hi"}]}`))
	res, err := http.DefaultClient.Do(req)
	if err != nil {
		t.Fatal(err)
	}
	stop()
	res.Body.Close()
	select {
	case <-wait.ended:
	case <-time.After(5 * time.Second):
		t.Fatal("the reply went on after the learner left")
	}
	time.Sleep(200 * time.Millisecond) // a wrong refund would come now
	if n := left("limit-learner-1", "UTC"); n != 3 {
		t.Errorf("after leaving: %v left, want 3", n)
	}

	// A reply that failed by itself is given back, to the site's count too.
	api.tutor = &fakeTutor{err: errors.New("network down")}
	ask("limit-learner-1", "UTC")
	if n := left("limit-learner-2", "UTC"); n != 3 {
		t.Errorf("after a failure: %v left, want 3", n)
	}

	// New learner ids and other time zones share the site's limit.
	api.tutor = &fakeTutor{}
	for i, tz := range []string{"Pacific/Kiritimati", "Pacific/Pago_Pago", "Asia/Yangon"} {
		if code, _ := ask("limit-learner-"+string(rune('3'+i)), tz); code != 200 {
			t.Errorf("message %d: %d", i+2, code)
		}
	}
	code, m := ask("limit-learner-9", "Pacific/Kiritimati")
	if msg, _ := m["error"].(string); code != http.StatusTooManyRequests || !strings.Contains(msg, "Pip has answered") {
		t.Errorf("over the site's limit: %d %v", code, m)
	}
	if n := left("limit-learner-9", "Pacific/Pago_Pago"); n != 0 {
		t.Errorf("over the site's limit: %v left", n)
	}
}
