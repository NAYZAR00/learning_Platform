package main

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	mrand "math/rand/v2"
	"net/http"
	"net/http/httptest"
	"os"
	"strings"
	"testing"
)

func TestPyCourseFlow(t *testing.T) {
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
	py, err := loadPyCourse(pg, true)
	if err != nil {
		t.Fatal(err)
	}
	api.practice, api.py, api.runner = bank, py, runner
	srv := httptest.NewServer(api.Routes())
	defer srv.Close()

	call := func(method, path string, body any) (int, map[string]any, string) {
		var r io.Reader
		if body != nil {
			b, _ := json.Marshal(body)
			r = strings.NewReader(string(b))
		}
		req, _ := http.NewRequest(method, srv.URL+path, r)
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
	me := "course-learner-1"
	q := "?learner=" + me + "&tz=UTC"
	submit := func(id, code string) map[string]any {
		st, m, raw := call("POST", "/api/practice/challenges/"+id+"/submit", map[string]string{"learner": me, "tz": "UTC", "code": code})
		if st != 200 {
			t.Fatalf("submit %s: %d %.300s", id, st, raw)
		}
		return m
	}
	passQuiz := func(lid string) map[string]any {
		n := len(py.lessons[lid].Quiz)
		st, m, raw := call("POST", "/api/course/lessons/"+lid+"/quiz", map[string]any{"learner": me, "tz": "UTC", "correct": n, "total": n, "wrong": []string{}})
		if st != 200 || m["passed"] != true {
			t.Fatalf("quiz %s: %d %.300s", lid, st, raw)
		}
		return m
	}

	st, view, _ := call("GET", "/api/course"+q, nil)
	ls := view["lessons"].(map[string]any)
	if st != 200 || ls["py-m01-l01"].(map[string]any)["unlocked"] != true || ls["py-m01-l02"].(map[string]any)["unlocked"] != false {
		t.Fatalf("course view: %v", view["lessons"])
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m01-l02"+q, nil); st != 403 {
		t.Fatalf("lesson 2 should be locked, got %d", st)
	}
	st, _, raw := call("GET", "/api/course/lessons/py-m01-l01"+q, nil)
	if st != 200 || strings.Contains(raw, "testsCode") || strings.Contains(raw, `"solution"`) {
		t.Fatalf("lesson 1: %d %.300s", st, raw)
	}
	// Locked tasks can't be run or opened.
	if st, _, _ := call("POST", "/api/practice/challenges/py-m01-l03-e01/submit", map[string]string{"learner": me, "code": "print(1)"}); st != 403 {
		t.Fatalf("locked task ran: %d", st)
	}
	// A failed quiz gives nothing and doesn't unlock; wrong answers cost hearts.
	st, fail, _ := call("POST", "/api/course/lessons/py-m01-l01/quiz", map[string]any{"learner": me, "correct": 3, "total": 9, "wrong": []string{"py-m01-l01-q1", "py-m01-l01-q2"}})
	if st != 200 || fail["passed"] != false || xpOf(fail) != 0 || len(fail["weak"].([]any)) == 0 {
		t.Fatalf("failed quiz: %v", fail)
	}
	if st, h, _ := call("POST", "/api/course/lessons/py-m01-l01/wrong", map[string]string{"learner": me}); st != 200 || h["hearts"].(map[string]any)["count"].(float64) != MaxHearts-1 {
		t.Fatalf("heart: %d %v", st, h)
	}
	ok := passQuiz("py-m01-l01")
	if ok["firstPass"] != true || xpOf(ok) < float64(XPCourseQuiz+9*XPExercise) || ok["next"].(map[string]any)["id"] != "py-m01-l02" {
		t.Fatalf("pass quiz: %v", ok)
	}
	if again := passQuiz("py-m01-l01"); again["firstPass"] != false || xpOf(again) != 0 {
		t.Fatalf("second pass paid again: %v", again)
	}
	// Course tasks use the sandbox, typed input included.
	e1 := py.Tasks["py-m01-l01-e01"]
	if r := submit(e1.ID, e1.Starter); r["ok"] != false {
		t.Fatalf("starter passed: %v", r)
	}
	if r := submit(e1.ID, e1.Solution); r["ok"] != true || r["practice"].(map[string]any)["xp"].(float64) != 10 {
		t.Fatalf("solve: %v", r)
	}
	for _, tk := range py.Tasks {
		if tk.Stdin != "" && tk.Lesson == "py-m01-l01" {
			if r := submit(tk.ID, tk.Solution); r["ok"] != true {
				t.Fatalf("stdin task %s: %v", tk.ID, r["result"])
			}
		}
	}
	// Course tasks stay out of Coding Practice.
	_, prac, _ := call("GET", "/api/practice/progress"+q, nil)
	if prac["stats"].(map[string]any)["submits"].(float64) != 0 {
		t.Fatalf("course submits leaked into practice stats: %v", prac["stats"])
	}

	// Module 2 waits for Module 1 to be completed.
	if st, _, _ := call("GET", "/api/course/lessons/py-m02-l01"+q, nil); st != 403 {
		t.Fatalf("module 2 open before module 1 is complete: %d", st)
	}

	// The exam waits for every quiz.
	if st, _, _ := call("POST", "/api/course/modules/py-m01/exam", map[string]string{"learner": me}); st != 403 {
		t.Fatalf("exam should be locked: %d", st)
	}
	for _, l := range py.moduleLessons("py-m01")[1:] {
		passQuiz(l.ID)
	}
	// The practical test: no hints, no Pip.
	st, tv, raw := call("GET", "/api/practice/challenges/py-m01-t1"+q, nil)
	if st != 200 || strings.Contains(raw, `"hints"`) || tv["course"].(map[string]any)["assessment"] != "test" {
		t.Fatalf("test task: %d %.300s", st, raw)
	}
	if st, _, _ := call("POST", "/api/practice/challenges/py-m01-t1/assistant", map[string]any{"learner": me, "messages": []map[string]string{{"role": "user", "content": "hi"}}}); st != 403 {
		t.Fatalf("assistant during test: %d", st)
	}

	// Exam: a wrong attempt, then a right one.
	start := func() (string, []any) {
		st, m, raw := call("POST", "/api/course/modules/py-m01/exam", map[string]string{"learner": me})
		if st != 200 || strings.Contains(raw, `"answer"`) || strings.Contains(raw, "explain") || strings.Contains(raw, "whys") {
			t.Fatalf("exam start leaks answers: %d %.400s", st, raw)
		}
		return m["session"].(string), m["questions"].([]any)
	}
	sid, qs := start()
	if len(qs) != 20 {
		t.Fatalf("exam has %d questions", len(qs))
	}
	st, bad, _ := call("POST", "/api/course/modules/py-m01/exam/submit", map[string]any{"learner": me, "session": sid, "answers": map[string]any{}})
	if st != 200 || bad["passed"] != false || len(bad["weak"].([]any)) == 0 || xpOf(bad) != 0 {
		t.Fatalf("empty exam: %v", bad)
	}
	if st, _, _ := call("POST", "/api/course/modules/py-m01/exam/submit", map[string]any{"learner": me, "session": sid, "answers": map[string]any{}}); st != 409 {
		t.Fatalf("resubmitted exam: %d", st)
	}
	byID := map[string]*pyQuestion{}
	for _, x := range py.Exams["py-m01"].Pool {
		byID[x.ID] = x
	}
	sid, qs = start()
	answers := map[string]any{}
	for _, raw := range qs {
		shown := raw.(map[string]any)
		x := byID[shown["id"].(string)]
		switch x.Type {
		case "blanks":
			var picks []int
			for _, a := range x.Answers {
				for i, w := range x.Bank {
					if w == a {
						picks = append(picks, i)
						break
					}
				}
			}
			answers[x.ID] = picks
		case "arrange":
			used := map[int]bool{}
			var picks []int
			for _, want := range x.Lines {
				for i, l := range shown["lines"].([]any) {
					if l == want && !used[i] {
						used[i] = true
						picks = append(picks, i)
						break
					}
				}
			}
			answers[x.ID] = picks
		case "match":
			var picks []int
			for _, pair := range x.Pairs {
				for i, r := range shown["right"].([]any) {
					if r == pair[1] {
						picks = append(picks, i)
						break
					}
				}
			}
			answers[x.ID] = picks
		default:
			answers[x.ID] = x.Answer
		}
	}
	st, good, raw := call("POST", "/api/course/modules/py-m01/exam/submit", map[string]any{"learner": me, "tz": "UTC", "session": sid, "answers": answers})
	if st != 200 || good["score"].(float64) != 100 || good["firstPass"] != true || xpOf(good) < XPCourseExam {
		t.Fatalf("perfect exam: %d %.600s", st, raw)
	}

	// Practical test and project finish the module.
	for _, id := range py.Tests["py-m01"] {
		submit(id, py.Tasks[id].Solution)
	}
	if st, _, _ := call("GET", "/api/course/modules/py-m01/certificate"+q, nil); st != 403 {
		t.Fatalf("certificate before the project: %d", st)
	}
	proj := py.Tasks[py.Projects["py-m01"]]
	done := submit(proj.ID, proj.Solution)
	if done["course"].(map[string]any)["moduleCompleted"] != true {
		t.Fatalf("project didn't finish the module: %v", done["course"])
	}
	st, mv, _ := call("GET", "/api/course/modules/py-m01"+q, nil)
	ms := mv["state"].(map[string]any)
	if st != 200 || ms["completed"] != true || ms["testPassed"] != true || ms["testScore"].(float64) != 1 {
		t.Fatalf("module state: %v", ms)
	}
	st, cert, _ := call("GET", "/api/course/modules/py-m01/certificate"+q, nil)
	if st != 200 || cert["module"] != "Introduction to Python" {
		t.Fatalf("certificate: %d %v", st, cert)
	}
	// Module 2 opens, and its input() tasks run in the sandbox with typed answers,
	// echoed after each prompt, and pass hidden reruns with other answers.
	if st, _, _ := call("GET", "/api/course/lessons/py-m02-l01"+q, nil); st != 200 {
		t.Fatalf("module 2 still locked after module 1: %d", st)
	}
	for i := 1; i <= 7; i++ {
		passQuiz(fmt.Sprintf("py-m02-l%02d", i))
	}
	hello := py.Tasks["py-m02-l08-e01"]
	if r := submit(hello.ID, `name = input("Name: ")`+"\nprint(\"Hello, Ana!\")"); r["ok"] != false {
		t.Fatalf("hard-coded greeting passed the hidden rerun: %v", r["result"])
	}
	for _, tk := range py.Tasks {
		if tk.Lesson == "py-m02-l08" && tk.Stdin != "" {
			if r := submit(tk.ID, tk.Solution); r["ok"] != true {
				t.Fatalf("input task %s: %v", tk.ID, r["result"])
			}
		}
	}
	// Module 3 stays locked until Module 2 is completed; its input tasks
	// (with empty answers in the hidden reruns) pass with the solutions.
	if st, _, _ := call("GET", "/api/course/lessons/py-m03-l01"+q, nil); st != 403 {
		t.Fatalf("module 3 open before module 2 is complete: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m02', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m03-l01"+q, nil); st != 200 {
		t.Fatalf("module 3 still locked after module 2: %d", st)
	}
	for i := 1; i <= 4; i++ {
		passQuiz(fmt.Sprintf("py-m03-l%02d", i))
	}
	for _, tk := range py.Tasks {
		if tk.Lesson == "py-m03-l05" && tk.Stdin != "" {
			if r := submit(tk.ID, tk.Solution); r["ok"] != true {
				t.Fatalf("input task %s: %v", tk.ID, r["result"])
			}
		}
	}
	// Module 4 (7 lessons) waits for Module 3; its project's short-circuit
	// division passes, and a version that divides by zero fails.
	if st, _, _ := call("GET", "/api/course/lessons/py-m04-l01"+q, nil); st != 403 {
		t.Fatalf("module 4 open before module 3 is complete: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m03', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m04-l07"+q, nil); st != 403 {
		t.Fatalf("lesson 7 of module 4 open before its earlier quizzes: %d", st)
	}
	for i := 1; i <= 6; i++ {
		passQuiz(fmt.Sprintf("py-m04-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m04-l07"+q, nil); st != 200 {
		t.Fatalf("module 4 lesson 7 still locked: %d", st)
	}
	passQuiz("py-m04-l07")
	calc := py.Tasks["py-m04-project"]
	if r := submit(calc.ID, calc.Solution); r["ok"] != true {
		t.Fatalf("calculator project solution: %v", r["result"])
	}
	unsafe := strings.ReplaceAll(calc.Solution, "safe and ", "")
	if r := submit(calc.ID, unsafe); r["ok"] != false {
		t.Fatalf("calculator that divides by zero passed: %v", r["result"])
	}

	// Module 5 (8 lessons) waits for Module 4; its Text Analyser project must
	// fail when the search forgets to ignore capitals.
	if st, _, _ := call("GET", "/api/course/lessons/py-m05-l01"+q, nil); st != 403 {
		t.Fatalf("module 5 open before module 4 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m04', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m05-l08"+q, nil); st != 403 {
		t.Fatalf("module 5 lesson 8 open before lesson 7's quiz: %d", st)
	}
	for i := 1; i <= 8; i++ {
		passQuiz(fmt.Sprintf("py-m05-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m05-l08"+q, nil); st != 200 {
		t.Fatalf("module 5 lesson 8 still locked: %d", st)
	}
	ta := py.Tasks["py-m05-project"]
	if r := submit(ta.ID, ta.Solution); r["ok"] != true {
		t.Fatalf("text analyser project solution: %v", r["result"])
	}
	caseSensitive := strings.Replace(ta.Solution, "target = word.lower()", "target = word", 1)
	if r := submit(ta.ID, caseSensitive); r["ok"] != false {
		t.Fatalf("case-sensitive text analyser passed: %v", r["result"])
	}

	// Module 6 (7 lessons) waits for Module 5; its cinema project must fail
	// when infants are charged the weekend extra.
	if st, _, _ := call("GET", "/api/course/lessons/py-m06-l01"+q, nil); st != 403 {
		t.Fatalf("module 6 open before module 5 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m05', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m06-l07"+q, nil); st != 403 {
		t.Fatalf("module 6 lesson 7 open before lesson 6's quiz: %d", st)
	}
	for i := 1; i <= 7; i++ {
		passQuiz(fmt.Sprintf("py-m06-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m06-l07"+q, nil); st != 200 {
		t.Fatalf("module 6 lesson 7 still locked: %d", st)
	}
	cinema := py.Tasks["py-m06-project"]
	if r := submit(cinema.ID, cinema.Solution); r["ok"] != true {
		t.Fatalf("cinema project solution: %v", r["result"])
	}
	chargesInfants := strings.Replace(cinema.Solution, "1.5 if base > 0 else 0.0", "1.5", 1)
	if chargesInfants == cinema.Solution {
		t.Fatal("cinema mutation did not apply")
	}
	if r := submit(cinema.ID, chargesInfants); r["ok"] != false {
		t.Fatalf("cinema that charges infants at the weekend passed: %v", r["result"])
	}

	// Module 7 (8 lessons) waits for Module 6; its guessing game must fail
	// when the hint range can grow again after a careless guess.
	if st, _, _ := call("GET", "/api/course/lessons/py-m07-l01"+q, nil); st != 403 {
		t.Fatalf("module 7 open before module 6 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m06', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m07-l08"+q, nil); st != 403 {
		t.Fatalf("module 7 lesson 8 open before lesson 7's quiz: %d", st)
	}
	for i := 1; i <= 8; i++ {
		passQuiz(fmt.Sprintf("py-m07-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m07-l08"+q, nil); st != 200 {
		t.Fatalf("module 7 lesson 8 still locked: %d", st)
	}
	game := py.Tasks["py-m07-project"]
	if r := submit(game.ID, game.Solution); r["ok"] != true {
		t.Fatalf("guessing game solution: %v", r["result"])
	}
	growingRange := strings.Replace(game.Solution, "if guess >= low:\n            ", "", 1)
	if growingRange == game.Solution {
		t.Fatal("guessing game mutation did not apply")
	}
	if r := submit(game.ID, growingRange); r["ok"] != false {
		t.Fatalf("guessing game whose hint range grows passed: %v", r["result"])
	}

	// Module 8 (9 lessons) waits for Module 7; its student manager must fail
	// when a tie for top student isn't settled alphabetically.
	if st, _, _ := call("GET", "/api/course/lessons/py-m08-l01"+q, nil); st != 403 {
		t.Fatalf("module 8 open before module 7 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m07', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m08-l09"+q, nil); st != 403 {
		t.Fatalf("module 8 lesson 9 open before lesson 8's quiz: %d", st)
	}
	for i := 1; i <= 9; i++ {
		passQuiz(fmt.Sprintf("py-m08-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m08-l09"+q, nil); st != 200 {
		t.Fatalf("module 8 lesson 9 still locked: %d", st)
	}
	manager := py.Tasks["py-m08-project"]
	if r := submit(manager.ID, manager.Solution); r["ok"] != true {
		t.Fatalf("student manager solution: %v", r["result"])
	}
	unsortedTie := strings.Replace(manager.Solution, "for name in sorted(averages):", "for name in averages:", 1)
	if unsortedTie == manager.Solution {
		t.Fatal("student manager mutation did not apply")
	}
	if r := submit(manager.ID, unsortedTie); r["ok"] != false {
		t.Fatalf("student manager that ignores the tie rule passed: %v", r["result"])
	}

	// Module 9 (12 lessons) waits for Module 8; its quiz app must fail when the
	// topic breakdown ignores the alphabetical tie rule or changes a global.
	if st, _, _ := call("GET", "/api/course/lessons/py-m09-l01"+q, nil); st != 403 {
		t.Fatalf("module 9 open before module 8 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m08', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m09-l12"+q, nil); st != 403 {
		t.Fatalf("module 9 lesson 12 open before lesson 11's quiz: %d", st)
	}
	for i := 1; i <= 12; i++ {
		passQuiz(fmt.Sprintf("py-m09-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m09-l12"+q, nil); st != 200 {
		t.Fatalf("module 9 lesson 12 still locked: %d", st)
	}
	quizApp := py.Tasks["py-m09-project"]
	if r := submit(quizApp.ID, quizApp.Solution); r["ok"] != true {
		t.Fatalf("quiz app solution: %v", r["result"])
	}
	for name, bad := range map[string]string{
		"ignores the tie rule": strings.Replace(quizApp.Solution, "key=lambda pair: (-percent(*pair[1]), pair[0])", "key=lambda pair: -percent(*pair[1])", 1),
		"uses a global":        strings.Replace(quizApp.Solution, "    best = None\n", "    global best\n    best = None\n", 1),
	} {
		if bad == quizApp.Solution {
			t.Fatalf("quiz app mutation %q did not apply", name)
		}
		if r := submit(quizApp.ID, bad); r["ok"] != false {
			t.Fatalf("quiz app that %s passed: %v", name, r["result"])
		}
	}

	// Module 10 (9 lessons) waits for Module 9; its expense tracker must fail
	// when an empty undo crashes or the budget check is skipped.
	if st, _, _ := call("GET", "/api/course/lessons/py-m10-l01"+q, nil); st != 403 {
		t.Fatalf("module 10 open before module 9 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m09', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m10-l09"+q, nil); st != 403 {
		t.Fatalf("module 10 lesson 9 open before lesson 8's quiz: %d", st)
	}
	for i := 1; i <= 9; i++ {
		passQuiz(fmt.Sprintf("py-m10-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m10-l09"+q, nil); st != 200 {
		t.Fatalf("module 10 lesson 9 still locked: %d", st)
	}
	tracker := py.Tasks["py-m10-project"]
	if r := submit(tracker.ID, tracker.Solution); r["ok"] != true {
		t.Fatalf("expense tracker solution: %v", r["result"])
	}
	for name, bad := range map[string]string{
		"crashes on an empty undo": strings.Replace(tracker.Solution, "        except IndexError:\n            print(\"Nothing to undo\")\n", "", 1),
		"skips the budget check":   strings.Replace(tracker.Solution, "    if amount > left:\n", "    if amount > left + 1000:\n", 1),
	} {
		if bad == tracker.Solution {
			t.Fatalf("expense tracker mutation %q did not apply", name)
		}
		if r := submit(tracker.ID, bad); r["ok"] != false {
			t.Fatalf("expense tracker that %s passed: %v", name, r["result"])
		}
	}

	// Module 11 (9 lessons) waits for Module 10; its contact book must fail
	// when a damaged file crashes it or the saved contacts are ignored.
	if st, _, _ := call("GET", "/api/course/lessons/py-m11-l01"+q, nil); st != 403 {
		t.Fatalf("module 11 open before module 10 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m10', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m11-l09"+q, nil); st != 403 {
		t.Fatalf("module 11 lesson 9 open before lesson 8's quiz: %d", st)
	}
	for i := 1; i <= 9; i++ {
		passQuiz(fmt.Sprintf("py-m11-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m11-l09"+q, nil); st != 200 {
		t.Fatalf("module 11 lesson 9 still locked: %d", st)
	}
	book := py.Tasks["py-m11-project"]
	if r := submit(book.ID, book.Solution); r["ok"] != true {
		t.Fatalf("contact book solution: %v", r["result"])
	}
	for name, bad := range map[string]string{
		"crashes on a damaged file": strings.Replace(book.Solution, "    except json.JSONDecodeError:\n        print(f\"{FILE} is damaged: starting a new book\")\n        return []\n", "", 1),
		"ignores the saved file":    strings.Replace(book.Solution, "            contacts = json.load(f)\n", "            contacts = []\n", 1),
	} {
		if bad == book.Solution {
			t.Fatalf("contact book mutation %q did not apply", name)
		}
		if r := submit(book.ID, bad); r["ok"] != false {
			t.Fatalf("contact book that %s passed: %v", name, r["result"])
		}
	}

	// Module 12 (7 lessons) waits for Module 11; its file manager must fail
	// when paths can escape the files folder or mv only copies.
	if st, _, _ := call("GET", "/api/course/lessons/py-m12-l01"+q, nil); st != 403 {
		t.Fatalf("module 12 open before module 11 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m11', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m12-l07"+q, nil); st != 403 {
		t.Fatalf("module 12 lesson 7 open before lesson 6's quiz: %d", st)
	}
	for i := 1; i <= 7; i++ {
		passQuiz(fmt.Sprintf("py-m12-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m12-l07"+q, nil); st != 200 {
		t.Fatalf("module 12 lesson 7 still locked: %d", st)
	}
	fm := py.Tasks["py-m12-project"]
	if r := submit(fm.ID, fm.Solution); r["ok"] != true {
		t.Fatalf("file manager solution: %v", r["result"])
	}
	for name, bad := range map[string]string{
		"lets paths escape the folder": strings.Replace(fm.Solution, "    if ROOT.resolve() not in path.resolve().parents:\n        return None\n", "", 1),
		"copies when asked to move":    strings.Replace(fm.Solution, "        shutil.move(str(src), str(destination(src, dst)))\n", "        shutil.copy(src, destination(src, dst))\n", 1),
	} {
		if bad == fm.Solution {
			t.Fatalf("file manager mutation %q did not apply", name)
		}
		if r := submit(fm.ID, bad); r["ok"] != false {
			t.Fatalf("file manager that %s passed: %v", name, r["result"])
		}
	}

	// Module 13 (11 lessons) waits for Module 12; its library must fail
	// when the loan limit is ignored or save writes nothing.
	if st, _, _ := call("GET", "/api/course/lessons/py-m13-l01"+q, nil); st != 403 {
		t.Fatalf("module 13 open before module 12 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m12', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m13-l11"+q, nil); st != 403 {
		t.Fatalf("module 13 lesson 11 open before lesson 10's quiz: %d", st)
	}
	for i := 1; i <= 11; i++ {
		passQuiz(fmt.Sprintf("py-m13-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m13-l11"+q, nil); st != 200 {
		t.Fatalf("module 13 lesson 11 still locked: %d", st)
	}
	lib := py.Tasks["py-m13-project"]
	if r := submit(lib.ID, lib.Solution); r["ok"] != true {
		t.Fatalf("library solution: %v", r["result"])
	}
	for name, bad := range map[string]string{
		"ignores the loan limit": strings.Replace(lib.Solution, "        if not member.can_borrow():\n", "        if False:\n", 1),
		"saves nothing":          strings.Replace(lib.Solution, "        Path(filename).write_text(json.dumps(data, indent=2), encoding=\"utf-8\")\n", "        data.clear()\n", 1),
	} {
		if bad == lib.Solution {
			t.Fatalf("library mutation %q did not apply", name)
		}
		if r := submit(lib.ID, bad); r["ok"] != false {
			t.Fatalf("library that %s passed: %v", name, r["result"])
		}
	}

	// Module 14 (9 lessons) waits for Module 13; its bank must fail
	// when a failed transfer isn't rolled back or transfers aren't audited.
	if st, _, _ := call("GET", "/api/course/lessons/py-m14-l01"+q, nil); st != 403 {
		t.Fatalf("module 14 open before module 13 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m13', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m14-l09"+q, nil); st != 403 {
		t.Fatalf("module 14 lesson 9 open before lesson 8's quiz: %d", st)
	}
	for i := 1; i <= 9; i++ {
		passQuiz(fmt.Sprintf("py-m14-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m14-l09"+q, nil); st != 200 {
		t.Fatalf("module 14 lesson 9 still locked: %d", st)
	}
	bk := py.Tasks["py-m14-project"]
	if r := submit(bk.ID, bk.Solution); r["ok"] != true {
		t.Fatalf("bank solution: %v", r["result"])
	}
	for name, bad := range map[string]string{
		"doesn't roll back":       strings.Replace(bk.Solution, "            account.balance = balance\n", "            pass\n", 1),
		"doesn't audit transfers": strings.Replace(bk.Solution, "    @audited\n    def transfer(", "    def transfer(", 1),
	} {
		if bad == bk.Solution {
			t.Fatalf("bank mutation %q did not apply", name)
		}
		if r := submit(bk.ID, bad); r["ok"] != false {
			t.Fatalf("bank that %s passed: %v", name, r["result"])
		}
	}

	// Module 15 (13 lessons) waits for Module 14; its visualizer must fail
	// when bubble sort doesn't stop early or the comparison table picks the wrong winner.
	if st, _, _ := call("GET", "/api/course/lessons/py-m15-l01"+q, nil); st != 403 {
		t.Fatalf("module 15 open before module 14 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m14', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m15-l13"+q, nil); st != 403 {
		t.Fatalf("module 15 lesson 13 open before lesson 12's quiz: %d", st)
	}
	for i := 1; i <= 13; i++ {
		passQuiz(fmt.Sprintf("py-m15-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m15-l13"+q, nil); st != 200 {
		t.Fatalf("module 15 lesson 13 still locked: %d", st)
	}
	vz := py.Tasks["py-m15-project"]
	if r := submit(vz.ID, vz.Solution); r["ok"] != true {
		t.Fatalf("visualizer solution: %v", r["result"])
	}
	for name, bad := range map[string]string{
		"doesn't stop bubble sort early": strings.Replace(vz.Solution, "        if not swapped:\n            break\n", "", 1),
		"picks the most comparisons":     strings.Replace(vz.Solution, "{min(results, key=results.get)}", "{max(results, key=results.get)}", 1),
	} {
		if bad == vz.Solution {
			t.Fatalf("visualizer mutation %q did not apply", name)
		}
		if r := submit(vz.ID, bad); r["ok"] != false {
			t.Fatalf("visualizer that %s passed: %v", name, r["result"])
		}
	}

	// Module 16: opens after module 15; its project is the REST API application.
	if st, _, _ := call("GET", "/api/course/lessons/py-m16-l01"+q, nil); st != 403 {
		t.Fatalf("module 16 open before module 15 was completed: %d", st)
	}
	if _, err := pg.pool.Exec(context.Background(), `INSERT INTO course_progress (learner_id, kind, ref, best, attempts, passed_at) VALUES ($1, 'module', 'py-m15', 1, 1, now()) ON CONFLICT DO NOTHING`, me); err != nil {
		t.Fatal(err)
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m16-l11"+q, nil); st != 403 {
		t.Fatalf("module 16 lesson 11 open before lesson 10's quiz: %d", st)
	}
	for i := 1; i <= 11; i++ {
		passQuiz(fmt.Sprintf("py-m16-l%02d", i))
	}
	if st, _, _ := call("GET", "/api/course/lessons/py-m16-l11"+q, nil); st != 200 {
		t.Fatalf("module 16 lesson 11 still locked: %d", st)
	}
	rest := py.Tasks["py-m16-project"]
	if r := submit(rest.ID, rest.Solution); r["ok"] != true {
		t.Fatalf("REST API solution: %v", r["result"])
	}
	for name, bad := range map[string]string{
		"never saves tasks": strings.Replace(rest.Solution, "        if self.path:\n            data", "        if False:\n            data", 1),
		"creates with 200":  strings.Replace(rest.Solution, "lambda: (201,", "lambda: (200,", 1),
	} {
		if bad == rest.Solution {
			t.Fatalf("REST API mutation %q did not apply", name)
		}
		if r := submit(rest.ID, bad); r["ok"] != false {
			t.Fatalf("REST API that %s passed: %v", name, r["result"])
		}
	}
	// pytest tasks: good tests pass, tests that check nothing don't.
	pt := py.Tasks["py-m16-l06-e01"]
	if r := submit(pt.ID, pt.Solution); r["ok"] != true {
		t.Fatalf("pytest task solution: %v", r["result"])
	}
	if r := submit(pt.ID, strings.ReplaceAll(pt.Solution, "    assert ", "    ")); r["ok"] != false {
		t.Fatalf("pytest task passed without asserts: %v", r["result"])
	}

	// XP, badges and level: 8 quizzes, exam, test, module, project and tasks.
	_, acad, _ := call("GET", "/api/academy/me"+q, nil)
	raw2, _ := json.Marshal(acad)
	for _, b := range []string{"py-lesson", "py-lessons-8", "py-module", "py-exam-100"} {
		if !strings.Contains(string(raw2), `"`+b+`"`) {
			t.Fatalf("badge %s missing: %.500s", b, raw2)
		}
	}
}

func xpOf(m map[string]any) float64 {
	e, _ := m["earned"].(map[string]any)
	v, _ := e["xp"].(float64)
	return v
}

// Every exam question of every module reaches the page complete, and grades right and wrong answers.
func TestExamQuestionsShownAndGraded(t *testing.T) {
	data, err := os.ReadFile("data/course/python.json")
	if err != nil {
		t.Fatal(err)
	}
	var pc struct {
		Exams map[string]*pyExam `json:"exams"`
	}
	if err := json.Unmarshal(data, &pc); err != nil {
		t.Fatal(err)
	}
	rng := mrand.New(mrand.NewPCG(1, 2))
	seen := map[string]int{}
	for mid, e := range pc.Exams {
		for _, q := range e.Pool {
			seen[q.Type]++
			v, order := showExamQuestion(q, rng)
			find := func(list []string, want string, used map[int]bool) int {
				for i, x := range list {
					if x == want && !used[i] {
						used[i] = true
						return i
					}
				}
				t.Fatalf("%s %s: %q isn't shown", mid, q.ID, want)
				return -1
			}
			var right, wrong any
			used, picks := map[int]bool{}, []int{}
			switch q.Type {
			case "choice", "output":
				if len(v.Options) != len(q.Options) {
					t.Fatalf("%s: options missing", q.ID)
				}
				right, wrong = q.Answer, (q.Answer+1)%len(q.Options)
			case "error":
				right, wrong = q.Answer, q.Answer+1
			case "blanks":
				for _, a := range q.Answers {
					picks = append(picks, find(v.Bank, a, used))
				}
			case "arrange":
				for _, l := range q.Lines {
					picks = append(picks, find(v.Lines, l, used))
				}
			case "match":
				if len(v.Left) != len(q.Pairs) {
					t.Fatalf("%s: left column missing", q.ID)
				}
				for _, p := range q.Pairs {
					picks = append(picks, find(v.Right, p[1], used))
				}
			default:
				t.Fatalf("%s: exams can't show %q questions", q.ID, q.Type)
			}
			if len(picks) > 0 {
				right = picks
				bad := append([]int(nil), picks...)
				bad[0] = -1
				wrong = bad
			}
			for _, c := range []struct {
				answer any
				ok     bool
			}{{right, true}, {wrong, false}, {nil, false}} {
				raw, _ := json.Marshal(c.answer)
				if ok, _, correct, _ := gradeExamAnswer(q, raw, order); ok != c.ok || correct == "" {
					t.Errorf("%s (%s): answer %s graded %v", q.ID, q.Type, raw, ok)
				}
			}
		}
	}
	if seen["match"] == 0 {
		t.Fatal("no matching questions checked")
	}
	t.Log(seen)
}
