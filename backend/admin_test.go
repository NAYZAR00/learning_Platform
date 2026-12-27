package main

import (
	"fmt"
	"strings"
	"testing"
	"time"
)

func adminServer(t *testing.T) (*API, string) {
	api, url := accountServer(t)
	var err error
	if api.practice, err = loadPracticeBank(api.pg, true); err != nil {
		t.Fatal(err)
	}
	if api.projects, err = loadProjects(); err != nil {
		t.Fatal(err)
	}
	return api, url
}

func TestRolesAndAdmin(t *testing.T) {
	api, url := adminServer(t)
	people := map[string]browser{}
	for _, n := range []string{"boss", "teach", "stu", "boss2"} {
		b := newBrowser(t, url)
		if code, m := b.do("POST", "/api/auth/signup", fmt.Sprintf(`{"username":%q,"password":"a long test phrase","learner":"admin-test-%s"}`, n, n)); code != 200 || m["account"].(map[string]any)["role"] != "student" {
			t.Fatalf("sign up %s: %d %v", n, code, m)
		}
		people[n] = b
	}
	boss, teach, stu, guest := people["boss"], people["teach"], people["stu"], newBrowser(t, url)
	if err := api.pg.MakeAdmin("missing"); err == nil {
		t.Error("made an admin of a missing account")
	}
	if err := api.pg.MakeAdmin("Boss"); err != nil {
		t.Fatal(err)
	}
	check := func(who string, b browser, method, path, body string, want int) map[string]any {
		t.Helper()
		code, m := b.do(method, path, body)
		if code != want {
			t.Errorf("%s %s %s: %d, want %d (%v)", who, method, path, code, want, m)
		}
		return m
	}
	check("boss", boss, "PATCH", "/api/admin/users/teach", `{"role":"instructor"}`, 200)

	var sid int64
	if err := api.pg.pool.QueryRow(t.Context(), `INSERT INTO practice_submissions (learner_id, challenge_id, mode, code, ok, passed, total, ms, day)
		VALUES ('admin-test-stu', 'pj-automation', 'submit', 'print(1)', true, 3, 3, 5, current_date) RETURNING id`).Scan(&sid); err != nil {
		t.Fatal(err)
	}
	sub := fmt.Sprintf("/api/admin/submissions/%d", sid)

	// The last day of the chart is today where the reader is, and today's sign-ups are on it.
	for _, tz := range []string{"Pacific/Kiritimati", "Pacific/Pago_Pago"} {
		loc, _ := time.LoadLocation(tz)
		m := check("boss", boss, "GET", "/api/admin/overview?days=7&tz="+tz, "", 200)
		byDay := m["byDay"].([]any)
		last := byDay[len(byDay)-1].(map[string]any)
		if len(byDay) != 7 || last["date"] != time.Now().In(loc).Format("2006-01-02") || last["signups"] != 4.0 {
			t.Errorf("%s: %d days, last %v", tz, len(byDay), last)
		}
	}

	// Every endpoint, for every kind of visitor.
	for _, c := range []struct {
		method, path, body string
		teach, boss        int
	}{
		{"GET", "/api/admin/overview?days=7", "", 200, 200},
		{"GET", "/api/admin/submissions", "", 200, 200},
		{"GET", sub, "", 200, 200},
		{"PUT", sub + "/review", `{"verdict":"changes","feedback":"Use a loop."}`, 200, 200},
		{"GET", "/api/admin/users", "", 403, 200},
		{"PATCH", "/api/admin/users/boss2", `{"role":"instructor"}`, 403, 200},
		{"GET", "/api/admin/announcements", "", 403, 200},
		{"POST", "/api/admin/announcements", `{"title":"Hello","text":"New course","days":7}`, 403, 201},
		{"DELETE", "/api/admin/announcements/999999", "", 403, 404},
		{"GET", "/api/admin/log", "", 403, 200},
	} {
		check("guest", guest, c.method, c.path, c.body, 401)
		check("student", stu, c.method, c.path, c.body, 403)
		check("instructor", teach, c.method, c.path, c.body, c.teach)
		check("admin", boss, c.method, c.path, c.body, c.boss)
	}

	// Bad input.
	check("boss", boss, "PATCH", "/api/admin/users/stu", `{"role":"king"}`, 400)
	check("boss", boss, "PATCH", "/api/admin/users/stu", `{}`, 400)
	check("boss", boss, "PATCH", "/api/admin/users/nobody", `{"role":"student"}`, 404)
	check("boss", boss, "PATCH", "/api/admin/users/boss", `{"role":"student"}`, 409)
	check("boss", boss, "PATCH", "/api/admin/users/boss", `{"suspended":true}`, 409)
	check("boss", boss, "PUT", sub+"/review", `{"verdict":"changes","feedback":" "}`, 400)
	check("boss", boss, "PUT", sub+"/review", `{"verdict":"good","feedback":"`+strings.Repeat("က", maxFeedback+1)+`"}`, 400)
	check("boss", boss, "PUT", sub+"/review", `{"verdict":"good","feedback":"`+strings.Repeat("က", maxFeedback)+`"}`, 200)
	check("boss", boss, "PUT", "/api/admin/submissions/999999/review", `{"verdict":"good"}`, 404)
	check("boss", boss, "POST", "/api/admin/announcements", `{"title":"","text":"x"}`, 400)
	check("boss", boss, "POST", "/api/admin/announcements", `{"title":"a","text":"x","days":999}`, 400)
	check("boss", boss, "GET", "/api/admin/submissions?kind=x", "", 400)

	// Lists, searches and the review filter. No learner id gets out.
	if m := check("boss", boss, "GET", "/api/admin/users?q=ST", "", 200); m["total"] != 1.0 {
		t.Errorf("search: %v", m)
	}
	if m := check("boss", boss, "GET", "/api/admin/users?q=%25", "", 200); m["total"] != 0.0 {
		t.Errorf("a %% matched: %v", m)
	}
	if m := check("teach", teach, "GET", "/api/admin/submissions?status=waiting", "", 200); m["total"] != 0.0 {
		t.Errorf("reviewed work still waits: %v", m)
	}
	for _, p := range []string{"/api/admin/users", "/api/admin/submissions?status=all&kind=all", sub, "/api/admin/overview", "/api/admin/log"} {
		if m := check("boss", boss, "GET", p, "", 200); strings.Contains(fmt.Sprint(m), "admin-test-") {
			t.Errorf("%s shows a learner id: %v", p, m)
		}
	}

	// The learner reads the review and the announcement, but not who wrote it.
	h := fmt.Sprint(check("stu", stu, "GET", "/api/practice/challenges/pj-automation/submissions?learner=admin-test-stu", "", 200))
	if !strings.Contains(h, "verdict:good") || strings.Contains(h, "boss") {
		t.Errorf("history: %.300s", h)
	}
	n := fmt.Sprint(check("stu", stu, "GET", "/api/academy/notifications?learner=admin-test-stu", "", 200))
	if !strings.Contains(n, "Feedback on Folder tidier") || !strings.Contains(n, "New course") {
		t.Errorf("notifications: %s", n)
	}

	// A suspended account is out at once and can't come back until restored.
	in := `{"username":"stu","password":"a long test phrase"}`
	check("boss", boss, "PATCH", "/api/admin/users/stu", `{"suspended":true}`, 200)
	check("stu", stu, "GET", "/api/academy/me?learner=admin-test-stu", "", 401)
	if m := check("stu", stu, "POST", "/api/auth/signin", in, 403); !strings.Contains(fmt.Sprint(m), "suspended") {
		t.Errorf("suspended sign-in: %v", m)
	}
	if m := check("stu", stu, "POST", "/api/auth/signin", `{"username":"stu","password":"wrong"}`, 403); strings.Contains(fmt.Sprint(m), "suspended") {
		t.Errorf("a wrong password learns about the suspension: %v", m)
	}
	check("boss", boss, "PATCH", "/api/admin/users/stu", `{"suspended":false}`, 200)
	check("stu", stu, "POST", "/api/auth/signin", in, 200)

	// Losing a role works on the next request.
	check("boss", boss, "PATCH", "/api/admin/users/teach", `{"role":"student"}`, 200)
	check("teach", teach, "GET", "/api/admin/overview", "", 403)

	// Two admins who remove each other at the same moment: one stays.
	check("boss", boss, "PATCH", "/api/admin/users/boss2", `{"role":"admin"}`, 200)
	done := make(chan bool)
	for me, other := range map[string]string{"boss": "boss2", "boss2": "boss"} {
		go func() { people[me].do("PATCH", "/api/admin/users/"+other, `{"role":"student"}`); done <- true }()
	}
	<-done
	<-done
	var admins int
	if err := api.pg.pool.QueryRow(t.Context(), `SELECT count(*) FROM accounts WHERE role = 'admin'`).Scan(&admins); err != nil || admins != 1 {
		t.Errorf("%d admins left (%v)", admins, err)
	}
}
