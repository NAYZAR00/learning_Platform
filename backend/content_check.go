package main

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"regexp"
	"slices"
	"strings"
	"sync"
)

// Before anything with code goes live, the code is run in the sandbox: the
// solution must pass every test, the starter must not, and the answers of the
// questions must be what Python really prints.

type contentProblem struct {
	Where string `json:"where"`
	Text  string `json:"text"`
	Note  bool   `json:"note"` // worth knowing, but it may go live
}

type contentChecker struct {
	runner CodeRunner
	cx     context.Context
	slots  chan struct{} // leaves a sandbox free for learners
	wg     sync.WaitGroup
	mu     sync.Mutex
	found  []contentProblem
	err    error
	ran    int
}

func (k *contentChecker) add(where, format string, args ...any) {
	k.mu.Lock()
	defer k.mu.Unlock()
	k.found = append(k.found, contentProblem{Where: where, Text: fmt.Sprintf(format, args...)})
}

func (k *contentChecker) run(where string, job RunJob, then func(RunResult)) {
	k.ran++
	k.wg.Add(1)
	go func() {
		defer k.wg.Done()
		k.slots <- struct{}{}
		res, err := k.runner.Run(k.cx, job)
		<-k.slots
		switch {
		case err != nil:
			k.mu.Lock()
			k.err = err
			k.mu.Unlock()
		case strings.HasPrefix(res.Error, "ModuleNotFoundError"):
			k.mu.Lock()
			k.found = append(k.found, contentProblem{where, "This needs a library that the sandbox doesn't have, so it wasn't checked. Try it yourself.", true})
			k.mu.Unlock()
		default:
			then(res)
		}
	}()
}

// checkContent runs what is new in raw compared with old (the live version, or nil).
func (a *API) checkContent(cx context.Context, kind string, raw json.RawMessage, old any) ([]contentProblem, error) {
	k := &contentChecker{runner: a.runner, cx: cx, slots: make(chan struct{}, 2), found: []contentProblem{}}
	if a.runner == nil {
		return nil, ErrRunnerOff
	}
	was, err := json.Marshal(old)
	if err != nil {
		return nil, err
	}
	switch kind {
	case kindChallenge, kindProject, kindPyTask:
		var d, before taskDoc
		if err := decodeDoc(raw, &d); err != nil {
			return nil, err
		}
		_ = json.Unmarshal(was, &before)
		same := func(x taskDoc) string {
			b, _ := json.Marshal([]any{x.Solution, x.Starter, x.Setup, x.Helpers, x.Tests, x.TimeLimit, x.Stdin})
			return string(b)
		}
		if same(d) != same(before) {
			k.task(d)
		}
	case kindLesson:
		var d, before lessonDoc
		if err := decodeDoc(raw, &d); err != nil {
			return nil, err
		}
		_ = json.Unmarshal(was, &before)
		if d.Example != "" && d.Example != before.Example {
			k.run("Example", RunJob{Code: d.Example}, func(r RunResult) {
				if r.Error != "" {
					k.mu.Lock()
					k.found = append(k.found, contentProblem{"Example", "The example stops with an error: " + r.Error, true})
					k.mu.Unlock()
				}
			})
		}
		for i, e := range d.Exercises {
			if !slices.ContainsFunc(before.Exercises, func(x Exercise) bool { return sameJSON(x, e) }) {
				k.question(fmt.Sprintf("Exercise %d", i+1), e, "", true)
			}
		}
	case kindPyLesson:
		var d, before pyLessonDoc
		if err := decodeDoc(raw, &d); err != nil {
			return nil, err
		}
		_ = json.Unmarshal(was, &before)
		for i, e := range d.Examples {
			if e.Varies || slices.ContainsFunc(before.Examples, func(x pyExample) bool { return x.Code == e.Code && x.Output == e.Output && sameJSON(x.Stdin, e.Stdin) }) {
				continue
			}
			where, stdin := fmt.Sprintf("Example %d", i+1), ""
			if e.Stdin != nil {
				stdin = *e.Stdin
			}
			k.run(where, RunJob{Code: e.Code, Stdin: stdin}, func(r RunResult) {
				if r.Error != "" {
					k.add(where, "The code stops with an error: %s", r.Error)
				} else if strings.TrimSpace(r.Output) != strings.TrimSpace(e.Output) {
					k.add(where, "The code prints something else: %s", r.Output)
				}
			})
		}
		for i, q := range d.Quiz {
			if !slices.ContainsFunc(before.Quiz, func(x quizItem) bool { return sameJSON(x.Exercise, q.Exercise) && x.Stdin == q.Stdin }) {
				k.question(fmt.Sprintf("Question %d", i+1), q.Exercise, q.Stdin, false)
			}
		}
	}
	k.wg.Wait()
	if k.err != nil {
		return nil, k.err
	}
	slices.SortStableFunc(k.found, func(a, b contentProblem) int { return strings.Compare(a.Where, b.Where) })
	return k.found, nil
}

func sameJSON(a, b any) bool {
	x, _ := json.Marshal(a)
	y, _ := json.Marshal(b)
	return string(x) == string(y)
}

func (k *contentChecker) task(d taskDoc) {
	all, real := writeTests(d.Setup, d.Helpers, d.Tests, true), writeTests(d.Setup, d.Helpers, d.Tests, false)
	job := RunJob{Code: d.Solution, Tests: all, Stdin: d.Stdin, TimeLimit: d.TimeLimit}
	k.run("Solution", job, func(r RunResult) { k.passes("Solution", r) })
	job.Tests, job.VisibleOnly = real, true
	k.run("Solution", job, func(r RunResult) {
		if !r.OK() && r.Error != "" {
			k.add("Solution", "It fails when only the tests that learners see run: %s", r.Error)
		}
	})
	job.Code, job.VisibleOnly = d.Starter, false
	k.run("Starter code", job, func(r RunResult) {
		if r.OK() {
			k.add("Starter code", "It already passes every test, so there is nothing to solve.")
		}
	})
}

func (k *contentChecker) passes(where string, r RunResult) {
	if r.Error != "" {
		k.add(where, "The code stops with an error: %s", r.Error)
		return
	}
	if len(r.Results) == 0 {
		k.add(where, "No test ran.")
	}
	for _, t := range r.Results {
		if !t.OK {
			k.add(where, "It fails the test %s: %s", t.Name, t.Msg)
		}
	}
}

var errorLine = regexp.MustCompile(`\(line (\d+)\)$`)

func (k *contentChecker) question(where string, e Exercise, stdin string, solution bool) {
	prints := func(code, want string) {
		k.run(where, RunJob{Code: code, Stdin: stdin}, func(r RunResult) {
			if name, _, _ := strings.Cut(r.Error, ":"); name != "" {
				if !strings.Contains(want, name) {
					k.add(where, "The code stops with an error: %s", r.Error)
				}
			} else if strings.TrimSpace(r.Output) != strings.TrimSpace(want) {
				k.add(where, "The code prints something else: %s", r.Output)
			}
		})
	}
	switch e.Type {
	case "output":
		prints(e.Code, e.Options[*e.Answer])
	case "blanks":
		if e.Expect != nil {
			code := e.Code
			for _, a := range e.Answers {
				code = strings.Replace(code, "___", a, 1)
			}
			prints(code, *e.Expect)
		}
	case "arrange":
		if e.Expect != nil {
			prints(strings.Join(e.Lines, "\n"), *e.Expect)
		}
	case "error":
		if e.Raises == "" {
			return
		}
		k.run(where, RunJob{Code: e.Code}, func(r RunResult) {
			if name, _, _ := strings.Cut(r.Error, ":"); name != e.Raises {
				if r.Error == "" {
					r.Error = "none"
				}
				k.add(where, "The code should stop with %s, but the error is: %s", e.Raises, r.Error)
			} else if m := errorLine.FindStringSubmatch(r.Error); m != nil && m[1] != fmt.Sprint(*e.Answer+1) {
				k.add(where, "Python finds the mistake on line %s, not on the line you chose.", m[1])
			}
		})
	case "write":
		tests := "_CODE = _SOURCE\n" + e.Tests
		if e.Solution != "" {
			k.run(where, RunJob{Code: e.Solution, Tests: tests}, func(r RunResult) { k.passes(where, r) })
		} else if solution {
			k.add(where, "Write a solution, so the tests can be checked.")
		} else {
			k.mu.Lock()
			k.found = append(k.found, contentProblem{where, "There is no solution, so the tests weren't checked.", true})
			k.mu.Unlock()
		}
		k.run(where, RunJob{Code: e.Starter, Tests: tests}, func(r RunResult) {
			if r.OK() {
				k.add(where, "The starter code already passes every test, so there is nothing to solve.")
			}
		})
	}
}

func hasCode(kind string) bool {
	return slices.Contains([]string{kindChallenge, kindProject, kindPyTask, kindLesson, kindPyLesson}, kind)
}

func runnerDown(err error) bool { return errors.Is(err, ErrRunnerOff) || errors.Is(err, ErrRunnerBusy) }
