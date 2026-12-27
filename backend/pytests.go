package main

import (
	"fmt"
	"strconv"
	"strings"
)

// The tests of a coding task are Python: some helper code, then one check(...)
// or check_raises(...) call per test. The editor shows them as a table, so this
// file turns that code into rows and rows into that code.

type taskTest struct {
	Name     string   `json:"name"`
	Call     string   `json:"call"`     // Python, run after the learner's code
	Expected string   `json:"expected"` // Python; empty when Raises is set
	Raises   string   `json:"raises"`   // an exception class
	Hidden   bool     `json:"hidden"`
	MaxMs    *float64 `json:"maxMs"`
	// What learners read when the code itself would confuse them.
	ShownCall     string `json:"shownCall"`
	ShownExpected string `json:"shownExpected"`
}

func pyString(s string) string {
	r := strings.NewReplacer("\\", "\\\\", "'", "\\'", "\n", "\\n", "\r", "\\r", "\t", "\\t")
	return "'" + r.Replace(s) + "'"
}

// writeTests is the code the sandbox runs. all shows the hidden tests too, for the author.
func writeTests(setup, helpers string, tests []taskTest, all bool) string {
	lines := []string{setup, helpers}
	bools := map[bool]string{true: "True", false: "False"}
	for _, t := range tests {
		hidden := bools[t.Hidden && !all]
		if t.Raises != "" {
			lines = append(lines, fmt.Sprintf("check_raises(%s, lambda: %s, %s, hidden=%s)", pyString(t.Name), t.Call, t.Raises, hidden))
			continue
		}
		ms := "None"
		if t.MaxMs != nil {
			ms = strconv.FormatFloat(*t.MaxMs, 'f', -1, 64)
		}
		lines = append(lines, fmt.Sprintf("check(%s, lambda: %s, %s, hidden=%s, max_ms=%s)", pyString(t.Name), t.Call, t.Expected, hidden, ms))
	}
	return strings.Join(lines, "\n") + "\n"
}

// readTests takes the code apart again. ok is false when it has another form.
func readTests(code, setup string) (helpers string, tests []taskTest, ok bool) {
	code = strings.TrimPrefix(code, setup+"\n")
	at := 0
	if !strings.HasPrefix(code, "check(") && !strings.HasPrefix(code, "check_raises(") {
		a, b := strings.Index(code, "\ncheck("), strings.Index(code, "\ncheck_raises(")
		if a < 0 || b >= 0 && b < a {
			a = b
		}
		if a < 0 {
			return "", nil, false
		}
		at = a + 1
	}
	helpers, code = strings.Trim(code[:at], "\n"), code[at:]
	for code = strings.TrimLeft(code, "\n"); code != ""; code = strings.TrimLeft(code, "\n") {
		raises := strings.HasPrefix(code, "check_raises(")
		if !raises && !strings.HasPrefix(code, "check(") {
			return "", nil, false
		}
		args, rest, ok := pyArgs(code[strings.IndexByte(code, '(')+1:])
		if !ok || len(args) < 4 || !strings.HasPrefix(args[1], "lambda: ") {
			return "", nil, false
		}
		code = rest
		name, ok := pyUnquote(args[0])
		if !ok {
			return "", nil, false
		}
		t := taskTest{Name: name, Call: strings.TrimPrefix(args[1], "lambda: ")}
		if raises {
			t.Raises = args[2]
		} else {
			t.Expected = args[2]
		}
		for _, kw := range args[3:] {
			switch k, v, _ := strings.Cut(kw, "="); k {
			case "hidden":
				t.Hidden = v == "True"
			case "max_ms":
				if v != "None" {
					ms, err := strconv.ParseFloat(v, 64)
					if err != nil {
						return "", nil, false
					}
					t.MaxMs = &ms
				}
			default:
				return "", nil, false
			}
		}
		tests = append(tests, t)
	}
	return helpers, tests, true
}

// pyArgs splits the arguments of a call at its own commas, up to the closing
// bracket. s starts after the opening one.
func pyArgs(s string) (args []string, rest string, ok bool) {
	depth, start := 0, 0
	for i := 0; i < len(s); i++ {
		switch c := s[i]; c {
		case '\'', '"':
			end := pyStringEnd(s, i)
			if end < 0 {
				return nil, "", false
			}
			i = end - 1
		case '#':
			return nil, "", false // a comment would swallow the rest of the call
		case '(', '[', '{':
			depth++
		case ')', ']', '}':
			if depth == 0 {
				if c != ')' {
					return nil, "", false
				}
				return append(args, strings.TrimSpace(s[start:i])), s[i+1:], true
			}
			depth--
		case ',':
			if depth == 0 {
				args = append(args, strings.TrimSpace(s[start:i]))
				start = i + 1
			}
		}
	}
	return nil, "", false
}

// pyStringEnd is the index after the string that starts at i.
func pyStringEnd(s string, i int) int {
	q := s[i : i+1]
	if strings.HasPrefix(s[i:], q+q+q) {
		q = q + q + q
	}
	for j := i + len(q); j < len(s); j++ {
		switch {
		case s[j] == '\\':
			j++
		case strings.HasPrefix(s[j:], q):
			return j + len(q)
		case s[j] == '\n' && len(q) == 1:
			return -1
		}
	}
	return -1
}

func pyUnquote(s string) (string, bool) {
	if len(s) < 2 || s[0] != '\'' && s[0] != '"' || pyStringEnd(s, 0) != len(s) {
		return "", false
	}
	var b strings.Builder
	for s = s[1 : len(s)-1]; s != ""; {
		if strings.HasPrefix(s, `\'`) || strings.HasPrefix(s, `\"`) {
			b.WriteByte(s[1])
			s = s[2:]
			continue
		}
		r, _, tail, err := strconv.UnquoteChar(s, 0)
		if err != nil {
			return "", false
		}
		b.WriteRune(r)
		s = tail
	}
	return b.String(), true
}

// testsReadBack checks that each field is one piece of Python that can't spill
// into the next, for example through a missing bracket.
func testsReadBack(tests []taskTest) error {
	for i, t := range tests {
		_, got, ok := readTests(writeTests("", "", []taskTest{t}, false), "")
		if !ok || len(got) != 1 || got[0].Call != strings.TrimSpace(t.Call) || got[0].Expected != strings.TrimSpace(t.Expected) || got[0].Raises != strings.TrimSpace(t.Raises) {
			return fmt.Errorf("test %d (%s): check the brackets, quotes and commas", i+1, t.Name)
		}
	}
	return nil
}
