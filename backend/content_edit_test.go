package main

import (
	"context"
	"encoding/json"
	"fmt"
	"net/http/httptest"
	"strings"
	"testing"
)

func builtIn(t *testing.T) Content {
	t.Helper()
	var c Content
	var err error
	if c.Practice, err = loadPracticeFile(); err != nil {
		t.Fatal(err)
	}
	if c.Projects, err = loadProjects(); err != nil {
		t.Fatal(err)
	}
	if c.Course, err = loadCourse(); err != nil {
		t.Fatal(err)
	}
	f, err := loadPyCourseFile()
	if err != nil {
		t.Fatal(err)
	}
	if c.Py, err = parsePyCourse(f); err != nil {
		t.Fatal(err)
	}
	return c
}

// Every built-in item can be opened in the editor and saved without changing.
func TestEveryItemSurvivesTheEditor(t *testing.T) {
	base := builtIn(t)
	var edits []contentEdit
	for _, kind := range contentKinds {
		rows := base.rows(kind)
		if len(rows) == 0 {
			t.Errorf("no %s", kind)
		}
		e := base.clone()
		for _, r := range rows {
			d := e.doc(kind, r.ID)
			raw, err := json.Marshal(d)
			if d == nil || err != nil {
				t.Fatalf("%s %s: no document (%v)", kind, r.ID, err)
			}
			edits = append(edits, contentEdit{kind, r.ID, "live", raw})
			if td, ok := d.(taskDoc); ok && len(td.Tests) == 0 {
				t.Errorf("%s %s: the tests can't be read", kind, r.ID)
			}
			if err := e.put(kind, r.ID, raw); err != nil {
				t.Errorf("%s %s: %v", kind, r.ID, err)
			}
		}
	}
	got, left, err := base.with(edits, nil)
	if err != nil || len(left) > 0 {
		t.Fatal(err, len(left))
	}
	same := func(what string, a, b any) {
		t.Helper()
		if !sameJSON(plain(a), plain(b)) {
			x, _ := json.Marshal(plain(a))
			y, _ := json.Marshal(plain(b))
			t.Errorf("%s changed:\n%.700s\n%.700s", what, x, y)
		}
	}
	same("the learning path", base.Course, got.Course)
	same("the outline", base.Py.Outline, got.Py.Outline)
	for id, l := range base.Course.Content {
		same(id, l, got.Course.Content[id])
	}
	for id, l := range base.Py.Lessons {
		same(id, l, got.Py.Lessons[id])
		if t.Failed() {
			break
		}
	}
	noTests := func(c *PracticeChallenge) PracticeChallenge { d := *c; d.TestsCode = ""; return d }
	check := func(id string, a, b *PracticeChallenge) {
		same(id, noTests(a), noTests(b))
		ha, ta, _ := readTests(a.TestsCode, a.Setup)
		hb, tb, _ := readTests(b.TestsCode, b.Setup)
		same(id+" tests", []any{ha, ta}, []any{hb, tb})
	}
	for id, c := range base.Practice.byID {
		check(id, c, got.Practice.byID[id])
	}
	for id, c := range base.Projects {
		check(id, c, got.Projects[id])
	}
	for id, c := range base.Py.Tasks {
		check(id, c, got.Py.Tasks[id])
		if t.Failed() {
			break
		}
	}
}

// plain drops empty values, which mean the same as missing ones.
func plain(v any) any {
	b, _ := json.Marshal(v)
	var x any
	_ = json.Unmarshal(b, &x)
	var clean func(any) any
	clean = func(v any) any {
		switch v := v.(type) {
		case map[string]any:
			for k, x := range v {
				if x = clean(x); x == nil || x == "" || x == false || sameJSON(x, []any{}) || sameJSON(x, map[string]any{}) {
					delete(v, k)
				} else {
					v[k] = x
				}
			}
		case []any:
			for i := range v {
				v[i] = clean(v[i])
			}
		}
		return v
	}
	return clean(x)
}

func TestReadTests(t *testing.T) {
	ms := 12.5
	in := []taskTest{
		{Name: "it's \"odd\"\n\\", Call: `f("a, (b", [1, {2: ')'}], '''x'y''')`, Expected: `(1, "2)")`, Hidden: true, MaxMs: &ms},
		{Name: "raises", Call: "f(lambda a, b: a)", Raises: "ValueError"},
	}
	help, out, ok := readTests(writeTests("import x", "def g():\n    check(1)", in, false), "import x")
	if !ok || help != "def g():\n    check(1)" || !sameJSON(in, out) {
		t.Errorf("%v %q\n%+v\n%+v", ok, help, in, out)
	}
	for _, bad := range []taskTest{{Name: "a", Call: "f(", Expected: "1"}, {Name: "a", Call: "f()", Expected: "1, hidden=False)\nimport os #"}, {Name: "a", Call: "f(), 1", Expected: "2"}, {Name: "a", Call: "f() # x", Expected: "2"}, {Name: "a", Call: "'x", Expected: "2"}} {
		if testsReadBack([]taskTest{bad}) == nil {
			t.Errorf("accepted %+v", bad)
		}
	}
}

// fakeRunner stands in for the sandbox: a solution is right when it says GOOD.
type fakeRunner struct{}

func (fakeRunner) Run(_ context.Context, j RunJob) (RunResult, error) {
	ok := strings.Contains(j.Code, "GOOD")
	return RunResult{Results: []TestResult{{Name: "t", OK: ok, Msg: "wrong"}}, Output: "GOOD"}, nil
}

func contentServer(t *testing.T, runner CodeRunner) (*API, map[string]browser) {
	api, url := adminServer(t)
	api.runner = runner
	h, err := api.Live(nil)
	if err != nil {
		t.Fatal(err)
	}
	srv := httptest.NewServer(h)
	t.Cleanup(srv.Close)
	people := map[string]browser{"guest": newBrowser(t, srv.URL)}
	for _, n := range []string{"boss", "teach", "stu"} {
		b := newBrowser(t, srv.URL)
		if code, m := b.do("POST", "/api/auth/signup", fmt.Sprintf(`{"username":%q,"password":"a long test phrase","learner":"content-test-%s"}`, n, n)); code != 200 {
			t.Fatal(url, code, m)
		}
		people[n] = b
	}
	if err := api.pg.MakeAdmin("boss"); err != nil {
		t.Fatal(err)
	}
	if code, m := people["boss"].do("PATCH", "/api/admin/users/teach", `{"role":"instructor"}`); code != 200 {
		t.Fatal(code, m)
	}
	return api, people
}

func js(v any) string { b, _ := json.Marshal(v); return string(b) }

func TestContentEditing(t *testing.T) {
	api, p := contentServer(t, fakeRunner{})
	boss, teach := p["boss"], p["teach"]
	do := func(b browser, method, path, body string, want int) map[string]any {
		t.Helper()
		code, m := b.do(method, path, body)
		if code != want {
			t.Fatalf("%s %s: %d, want %d (%.400v)", method, path, code, want, m)
		}
		return m
	}
	const at = "/api/admin/content/"
	save := func(b browser, kind, ref string, doc any, publish bool, base any, want int) map[string]any {
		t.Helper()
		return do(b, "PUT", at+kind+"/"+ref, js(map[string]any{"doc": doc, "publish": publish, "base": base}), want)
	}
	state := func(kind, ref, to string, want int) map[string]any {
		t.Helper()
		m := do(boss, "GET", at+kind+"/"+ref, "", 200)
		return do(boss, "POST", at+kind+"/"+ref+"/state", js(map[string]any{"state": to, "base": m["base"]}), want)
	}

	// Who may do what.
	for _, r := range [][2]string{{"GET", ""}, {"GET", "/challenge"}, {"GET", "/challenge/x"}, {"PUT", "/challenge/x"}, {"POST", "/challenge/x/check"}, {"POST", "/challenge/x/state"}, {"GET", "/challenge/x/versions/original"}} {
		do(p["guest"], r[0], "/api/admin/content"+r[1], "{}", 401)
		do(p["stu"], r[0], "/api/admin/content"+r[1], "{}", 403)
	}
	do(teach, "PUT", "/api/admin/translations", `{"texts":{"a":"b"}}`, 403)
	do(teach, "GET", "/api/admin/content", "", 200)
	do(teach, "GET", at+"nothing", "", 404)
	do(teach, "GET", at+"challenge/nothing", "", 404)

	// Edit a built-in challenge: a draft by an instructor, published by an admin.
	id := api.practice.Challenges[0].ID
	m := do(teach, "GET", at+"challenge/"+id, "", 200)
	doc := m["doc"].(map[string]any)
	if m["state"] != "original" || len(doc["tests"].([]any)) == 0 {
		t.Fatalf("%.500v", m)
	}
	doc["title"], doc["solution"] = "A new title", "# GOOD"
	save(teach, "challenge", id, doc, true, 0, 403)
	m = save(teach, "challenge", id, doc, false, 0, 200)
	if m["draft"] != true || m["state"] != "original" {
		t.Errorf("%.500v", m)
	}
	title := func() any {
		t.Helper()
		_, m := p["stu"].do("GET", "/api/practice/challenges/"+id+"?learner=content-test-stu", "")
		if c, ok := m["challenge"].(map[string]any); ok {
			return c["title"]
		}
		return m["title"]
	}
	was := title()
	if was == nil || was == "A new title" {
		t.Errorf("a draft is visible: %v", was)
	}
	save(boss, "challenge", id, doc, true, 0, 409) // it was changed since
	bad := map[string]any{}
	_ = json.Unmarshal([]byte(js(doc)), &bad)
	bad["solution"] = "wrong"
	if m := save(boss, "challenge", id, bad, true, m["base"], 422); len(m["problems"].([]any)) == 0 {
		t.Errorf("%v", m)
	}
	m = save(boss, "challenge", id, doc, true, m["base"], 200)
	if m["state"] != "edited" || m["draft"] != false || title() != "A new title" {
		t.Errorf("not live: %v %.300v", title(), m)
	}
	if m := do(boss, "GET", at+"challenge?state=changed", "", 200); m["total"] != 1.0 {
		t.Errorf("%v", m)
	}
	doc["title"] = "Third title"
	save(teach, "challenge", id, doc, false, m["base"], 200)
	if m := state("challenge", id, "hidden", 200); m["draft"] != true || m["doc"].(map[string]any)["title"] != "Third title" {
		t.Error("hiding lost the draft")
	}
	if title() != nil {
		t.Error("hidden, but learners still get it")
	}
	if m := state("challenge", id, "shown", 200); title() != "A new title" || m["draft"] != true || m["state"] != "edited" {
		t.Errorf("shown: %v", title())
	}
	if state("challenge", id, "original", 200); title() != was {
		t.Errorf("original: %v", title())
	}

	// A new course, unit and lesson. Learners see them once there is a lesson.
	units := func() int {
		t.Helper()
		return len(do(p["guest"], "GET", "/api/academy/course", "", 200)["units"].([]any))
	}
	n := units()
	c := save(boss, "course", "new", map[string]any{"title": "Web pages", "text": "Make a page.", "level": "Beginner", "icon": "code", "requires": []string{}}, true, 0, 201)
	if c["id"] != "c-web-pages" || c["state"] != "new" {
		t.Errorf("%v", c)
	}
	unit := map[string]any{"title": "First page", "description": "One page.", "color": "blue", "course": "c-web-pages", "requires": []string{}, "lessons": []string{}, "checkpoint": true}
	u := save(boss, "unit", "new", unit, true, 0, 201)
	uid := u["id"].(string)
	if units() != n {
		t.Error("an empty unit is visible")
	}
	lesson := map[string]any{"title": "What is a page?", "unit": uid, "objective": "Know it.", "explain": []string{"A page is text."}, "example": "",
		"exercises": []any{map[string]any{"type": "choice", "prompt": "What is it?", "options": []string{"Text", "A dog"}, "answer": 0, "explain": "Yes."}}}
	l := save(boss, "lesson", "new", lesson, true, 0, 201)
	lid := l["id"].(string)
	if units() != n+1 || lid != uid+"-n1" {
		t.Errorf("%d units, lesson %s", units(), lid)
	}
	do(p["stu"], "GET", "/api/academy/lessons/"+lid+"?learner=content-test-stu", "", 200)
	do(p["stu"], "GET", "/api/academy/lessons/"+uid+"-x?learner=content-test-stu", "", 403)
	do(p["stu"], "POST", "/api/academy/lessons/"+lid+"/complete", `{"learner":"content-test-stu","correct":1,"total":1}`, 200)
	do(p["stu"], "GET", "/api/academy/lessons/"+uid+"-x?learner=content-test-stu", "", 200)
	if m := state("course", "c-web-pages", "hidden", 422); !strings.Contains(m["error"].(string), "First page") {
		t.Errorf("%v", m)
	}
	state("unit", uid, "hidden", 422)
	state("lesson", lid, "hidden", 200)
	do(p["stu"], "GET", "/api/academy/me?learner=content-test-stu", "", 200)
	state("unit", uid, "hidden", 200)
	state("course", "c-web-pages", "hidden", 200)
	if units() != n {
		t.Error("the hidden course is still there")
	}
	state("unit", api.course.Units[0].ID, "hidden", 422)
	state("project", CapstoneID, "hidden", 422)

	// A badge that the learner earns with the next step.
	b := save(boss, "badge", "new", map[string]any{"title": "Two steps", "description": "Finish 2 steps", "icon": "star", "color": "blue", "metric": "lessons", "target": 1}, true, 0, 201)
	first := api.course.Units[0].Lessons[0].ID
	m = do(p["stu"], "POST", "/api/academy/lessons/"+first+"/complete", `{"learner":"content-test-stu","correct":1,"total":1}`, 200)
	if !strings.Contains(js(m), b["id"].(string)) {
		t.Errorf("no badge: %s", js(m))
	}
	state("badge", b["id"].(string), "hidden", 200)
	if m := do(p["stu"], "GET", "/api/academy/me?learner=content-test-stu", "", 200); !strings.Contains(js(m["badges"]), "Two steps") {
		t.Error("a hidden badge was taken away from someone who has it")
	}
	if m := do(boss, "GET", "/api/academy/me?learner=content-test-boss", "", 200); strings.Contains(js(m["badges"]), "Two steps") {
		t.Error("a hidden badge is shown")
	}

	// A new draft can be thrown away, also by an instructor.
	d := save(teach, "project", "new", map[string]any{"title": "My project"}, false, 0, 201)
	ref := d["id"].(string)
	if m := do(teach, "POST", at+"project/"+ref+"/state", js(map[string]any{"state": "hidden", "base": d["base"]}), 403); m == nil {
		t.Error("no answer")
	}
	if m := do(teach, "POST", at+"project/"+ref+"/state", js(map[string]any{"state": "discard", "base": d["base"]}), 200); m["gone"] != true {
		t.Errorf("%v", m)
	}

	do(boss, "PUT", "/api/admin/translations", `{"texts":{"Web pages":"ဝဘ်စာမျက်နှာများ"}}`, 200)
	if m := do(p["guest"], "GET", "/api/translations", "", 200); m["texts"].(map[string]any)["Web pages"] == nil {
		t.Errorf("%v", m)
	}

	// After a restart everything is as it was.
	before := js(do(p["guest"], "GET", "/api/academy/course", "", 200))
	h, err := api.Live(nil)
	if err != nil {
		t.Fatal(err)
	}
	srv := httptest.NewServer(h)
	defer srv.Close()
	if after := js(do(newBrowser(t, srv.URL), "GET", "/api/academy/course", "", 200)); after != before {
		t.Error("a restart changed the content")
	}
}

func TestContentInTheSandbox(t *testing.T) {
	r := newDockerRunner()
	if r == nil {
		t.Skip("no sandbox")
	}
	a := &API{runner: r}
	base := builtIn(t)
	c := base.clone()
	d := c.doc(kindChallenge, base.Practice.Challenges[0].ID).(taskDoc)
	checks := func(name, kind string, doc any, want ...string) {
		t.Helper()
		raw, _ := json.Marshal(doc)
		got, err := a.checkContent(t.Context(), kind, raw, nil)
		if err != nil {
			t.Fatal(name, err)
		}
		if len(got) != len(want) {
			t.Fatalf("%s: %+v, want %q", name, got, want)
		}
		for i, w := range want {
			if !strings.Contains(got[i].Text, w) {
				t.Errorf("%s: %+v, want %q", name, got[i], w)
			}
		}
	}
	checks("right", kindChallenge, d)
	x := d
	x.Starter = d.Solution
	checks("starter solves it", kindChallenge, x, "nothing to solve")
	x = d
	x.Solution = "1 +"
	checks("broken", kindChallenge, x, "SyntaxError", "SyntaxError")
	n, wrong := 0, "3"
	lesson := lessonDoc{Title: "a", Unit: "u01", LessonContent: LessonContent{Objective: "a", Explain: []string{"a"}, Exercises: []Exercise{
		{Type: "output", Prompt: "?", Code: "print(1 + 1)", Options: []string{wrong, "2"}, Answer: &n},
		{Type: "error", Prompt: "?", Code: "x = 1\nprint(y)", Raises: "NameError", Answer: &n},
	}}}
	checks("lesson", kindLesson, lesson, "prints something else: 2", "line 2")
}
