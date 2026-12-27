package main

import (
	"bytes"
	"encoding/json"
	"errors"
	"fmt"
	"log"
	"maps"
	"net/http"
	"regexp"
	"slices"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"unicode/utf8"
)

// Content that instructors and admins edit on the site. The built-in content
// (seeded from data/) is never changed: edits are versions in
// content_versions, laid over it. Publishing builds a whole new copy of the
// content and swaps it in, so a request that is being answered never sees half
// a change, and the server needn't restart.

type Content struct {
	Practice *PracticeBank
	Projects map[string]*PracticeChallenge
	Course   *Course
	Py       *PyCourse

	// While edits are laid over: units and courses may still be empty here.
	order map[string][]string // unit -> its steps in the order to use
	units []Unit
	stage []PathStage
}

const (
	kindChallenge = "challenge" // Practice Missions
	kindProject   = "project"
	kindCourse    = "course" // a world of the learning path
	kindUnit      = "unit"
	kindLesson    = "lesson"   // a lesson or challenge step of a unit
	kindPyLesson  = "pylesson" // the Python course
	kindPyTask    = "pytask"
	kindBadge     = "badge"
)

// In the order they are laid over: a lesson needs its unit, a unit its course.
var contentKinds = []string{kindCourse, kindUnit, kindLesson, kindChallenge, kindProject, kindPyLesson, kindPyTask, kindBadge}

type contentEdit struct {
	Kind, Ref, State string
	Data             json.RawMessage
}

// ---------- The live site ----------

type site struct {
	mu    sync.Mutex // one publish at a time
	base  Content    // the built-in content
	first Content    // the same, in the form that doc reads
	now   atomic.Pointer[liveSite]
	build func(Content) http.Handler
}

type liveSite struct {
	http.Handler
	content Content
}

func (s *site) ServeHTTP(w http.ResponseWriter, r *http.Request) { s.now.Load().ServeHTTP(w, r) }

func (s *site) swap(c Content) { s.now.Store(&liveSite{s.build(c), c}) }

// Live serves the API, and pages for everything else, with the edited content.
func (a *API) Live(pages http.Handler) (http.Handler, error) {
	s := &site{base: Content{Practice: a.practice, Projects: a.projects, Course: a.course, Py: a.py}}
	if a.contentReady() {
		s.first = s.base.clone()
	}
	a.site = s
	s.build = func(c Content) http.Handler {
		b := *a // everything else is shared
		b.practice, b.projects, b.course, b.py = c.Practice, c.Projects, c.Course, c.Py
		mux := b.Routes()
		if pages != nil {
			mux.Handle("/", pages)
		}
		return b.guard(mux)
	}
	c := s.base
	if a.pg != nil && a.contentReady() {
		cx, cancel := ctx()
		defer cancel()
		edits, err := contentEdits(cx, a.pg.pool)
		if err != nil {
			return nil, err
		}
		if len(edits) > 0 {
			c = s.base.withAll(edits)
			log.Printf("%d edited items laid over the built-in content", len(edits))
		}
	}
	s.swap(c)
	return s, nil
}

func (a *API) contentReady() bool {
	return a.practice != nil && a.projects != nil && a.course != nil && a.py != nil
}

// with lays the edits over the built-in content. An edit that no longer fits is
// left out and named in left, except the one that is strict: its error is returned.
func (base Content) with(edits []contentEdit, strict *contentEdit) (c Content, left []contentEdit, err error) {
	c = base.clone()
	for _, kind := range contentKinds {
		for i := range edits {
			e := &edits[i]
			if e.Kind != kind {
				continue
			}
			var err error
			switch e.State {
			case "live":
				err = c.put(kind, e.Ref, e.Data)
			case "hidden":
				if kind == kindBadge && e.Data != nil { // those who have it keep it
					err = c.putBadge(e.Ref, e.Data)
				}
				err = errors.Join(err, c.hide(kind, e.Ref))
			}
			if err == nil {
				continue
			}
			if strict != nil && strict.Kind == kind && strict.Ref == e.Ref {
				return c, nil, err
			}
			if strict == nil {
				log.Printf("edited %s %s is left out: %v", kind, e.Ref, err)
			}
			left = append(left, *e)
		}
	}
	return c, left, c.finish()
}

// withAll never fails: if the learning path doesn't fit together any more, it
// falls back to the built-in one.
func (base Content) withAll(edits []contentEdit) Content {
	c, _, err := base.with(edits, nil)
	if err == nil {
		return c
	}
	log.Printf("the edited learning path is left out: %v", err)
	rest := slices.DeleteFunc(slices.Clone(edits), func(e contentEdit) bool {
		return e.Kind == kindCourse || e.Kind == kindUnit || e.Kind == kindLesson
	})
	if c, _, err = base.with(rest, nil); err != nil {
		log.Printf("all edited content is left out: %v", err)
		return base
	}
	return c
}

func (base Content) clone() Content {
	c := Content{order: map[string][]string{}}
	p := *base.Practice
	p.Challenges = slices.Clone(p.Challenges)
	c.Practice = &p
	c.Projects = maps.Clone(base.Projects)
	c.Course = &Course{Content: maps.Clone(base.Course.Content), Badges: slices.Clone(base.Course.badges())}
	c.units, c.stage = slices.Clone(base.Course.Units), slices.Clone(base.Course.Stages)
	for i := range c.units {
		c.units[i].Lessons = slices.Clone(c.units[i].Lessons)
	}
	for i := range c.stage {
		c.stage[i].Units = slices.Clone(c.stage[i].Units)
	}
	py := *base.Py
	py.Lessons, py.lessons, py.Tasks = maps.Clone(py.Lessons), maps.Clone(py.lessons), maps.Clone(py.Tasks)
	c.Py = &py
	return c
}

func (c *Content) unit(id string) *Unit {
	for i := range c.units {
		if c.units[i].ID == id {
			return &c.units[i]
		}
	}
	return nil
}

func (c *Content) course(id string) *PathStage {
	for i := range c.stage {
		if c.stage[i].ID == id {
			return &c.stage[i]
		}
	}
	return nil
}

func (c *Content) step(id string) (*Unit, *PathLesson) {
	for i := range c.units {
		for j := range c.units[i].Lessons {
			if c.units[i].Lessons[j].ID == id {
				return &c.units[i], &c.units[i].Lessons[j]
			}
		}
	}
	return nil, nil
}

var kindRank = map[string]int{"lesson": 0, "challenge": 1, "checkpoint": 2}

// finish puts the learning path together and checks it.
func (c *Content) finish() error {
	empty := map[string]bool{}
	for i := range c.units {
		u := &c.units[i]
		at := map[string]int{} // steps that aren't in the list come after it
		for n, l := range u.Lessons {
			at[l.ID] = 1000 + n
		}
		for n, id := range c.order[u.ID] {
			at[id] = n
		}
		slices.SortStableFunc(u.Lessons, func(a, b PathLesson) int {
			if d := kindRank[a.Kind] - kindRank[b.Kind]; d != 0 {
				return d
			}
			return at[a.ID] - at[b.ID]
		})
		if !slices.ContainsFunc(u.Lessons, func(l PathLesson) bool { return l.Kind != "checkpoint" }) {
			if !strings.HasPrefix(u.ID, "u-") {
				return fmt.Errorf("the unit %s needs at least one lesson", u.Title)
			}
			empty[u.ID] = true // learners see a unit once it has a lesson
		}
	}
	for _, u := range c.units {
		if !empty[u.ID] {
			u.Requires = slices.DeleteFunc(slices.Clone(u.Requires), func(id string) bool { return empty[id] })
			c.Course.Units = append(c.Course.Units, u)
		}
	}
	slices.SortStableFunc(c.Course.Units, func(a, b Unit) int { return a.Number - b.Number })
	for _, s := range c.stage {
		s.Units = slices.DeleteFunc(slices.Clone(s.Units), func(id string) bool { return empty[id] })
		if len(s.Units) > 0 || !strings.HasPrefix(s.ID, "c-") {
			if len(s.Units) == 0 && s.ID != "projects" {
				return fmt.Errorf("the course %s needs at least one unit", s.Title)
			}
			c.Course.Stages = append(c.Course.Stages, s)
		}
	}
	have := map[string]int{}
	for _, ch := range c.Practice.Challenges {
		have[ch.Category]++
	}
	for _, cat := range c.Practice.Categories {
		if have[cat.ID] == 0 {
			return fmt.Errorf("%s needs at least one challenge", cat.Title)
		}
	}
	c.Practice.index()
	return c.Course.index()
}

// ---------- The documents that are edited ----------

type projectDoc struct {
	Text       string   `json:"text"`
	Area       string   `json:"area"`
	Hours      int      `json:"hours"`
	Needs      []string `json:"needs"`
	Objectives []string `json:"objectives"`
	Features   []string `json:"features"`
	Steps      []string `json:"steps"`
	Expected   string   `json:"expected"`
	Testing    []string `json:"testing"`
	Assessment []string `json:"assessment"`
}

type taskDoc struct {
	Title        string            `json:"title"`
	Category     string            `json:"category,omitempty"` // challenges only
	Kind         string            `json:"kind,omitempty"`     // challenges only
	Difficulty   string            `json:"difficulty"`
	Description  string            `json:"description"`
	Requirements []string          `json:"requirements"`
	Examples     []PracticeExample `json:"examples"`
	Constraints  []string          `json:"constraints"`
	Starter      string            `json:"starter"`
	Hints        []string          `json:"hints"`
	Solution     string            `json:"solution"`
	Setup        string            `json:"setup"`
	Helpers      string            `json:"helpers"`
	Tests        []taskTest        `json:"tests"`
	TimeLimit    float64           `json:"timeLimit"`
	Stdin        string            `json:"stdin"`
	Project      *projectDoc       `json:"project,omitempty"`
}

type courseDoc struct {
	Title    string   `json:"title"`
	Text     string   `json:"text"`
	Level    string   `json:"level"`
	Icon     string   `json:"icon"`
	Requires []string `json:"requires"`
}

type unitDoc struct {
	Title       string   `json:"title"`
	Description string   `json:"description"`
	Color       string   `json:"color"`
	Course      string   `json:"course"`
	Requires    []string `json:"requires"`
	Lessons     []string `json:"lessons"` // the order of the steps
	Checkpoint  bool     `json:"checkpoint"`
}

type lessonDoc struct {
	Title string `json:"title"`
	Unit  string `json:"unit"`
	LessonContent
}

type badgeDoc struct {
	Title       string `json:"title"`
	Description string `json:"description"`
	Icon        string `json:"icon"`
	Color       string `json:"color"`
	Metric      string `json:"metric"`
	Target      int    `json:"target"`
}

type pyBlock struct {
	Heading string `json:"heading,omitempty"`
	Title   string `json:"title,omitempty"`
	Body    string `json:"body"`
}

type pyExample struct {
	Title  string   `json:"title"`
	Code   string   `json:"code"`
	Output string   `json:"output"`
	Lines  []string `json:"lines"`
	Note   string   `json:"note"`
	Varies bool     `json:"varies"`
	Stdin  *string  `json:"stdin,omitempty"`
}

type quizItem struct {
	Exercise
	ID    string            `json:"id,omitempty"`
	Topic string            `json:"topic"`
	Whys  map[string]string `json:"whys,omitempty"`
	Stdin string            `json:"stdin,omitempty"`
}

type pyLessonDoc struct {
	Title        string      `json:"title"`
	Minutes      int         `json:"minutes"`
	Objectives   []string    `json:"objectives"`
	Intro        string      `json:"intro"`
	Definition   string      `json:"definition"`
	Why          string      `json:"why"`
	How          string      `json:"how"`
	Syntax       pySyntax    `json:"syntax"`
	Explanation  []pyBlock   `json:"explanation"`
	Examples     []pyExample `json:"examples"`
	Applications []pyBlock   `json:"applications"`
	Comparison   pyCompare   `json:"comparison"`
	Mistakes     []pyMistake `json:"mistakes"`
	Best         []string    `json:"best"`
	Summary      []string    `json:"summary"`
	Quiz         []quizItem  `json:"quiz"`
}

type pySyntax struct {
	Code  string   `json:"code"`
	Notes []string `json:"notes"`
}

type pyCompare struct {
	Title   string     `json:"title"`
	Intro   string     `json:"intro"`
	Columns []string   `json:"columns"`
	Rows    [][]string `json:"rows"`
}

type pyMistake struct {
	Title string `json:"title"`
	Wrong string `json:"wrong"`
	Right string `json:"right"`
	Why   string `json:"why"`
}

func decodeDoc(raw json.RawMessage, v any) error {
	dec := json.NewDecoder(bytes.NewReader(raw))
	dec.DisallowUnknownFields()
	if err := dec.Decode(v); err != nil {
		return fmt.Errorf("the form sent something unexpected (%v)", err)
	}
	return nil
}

// doc is an item as the editor gets it, or nil.
func (c *Content) doc(kind, ref string) any {
	switch kind {
	case kindChallenge:
		if ch := c.Practice.byID[ref]; ch != nil {
			return taskDocOf(ch, true)
		}
	case kindProject:
		if ch := c.Projects[ref]; ch != nil {
			return taskDocOf(ch, false)
		}
	case kindPyTask:
		if ch := c.Py.Tasks[ref]; ch != nil {
			d := taskDocOf(ch, false)
			d.Project = nil // a module project keeps its plan
			return d
		}
	case kindCourse:
		if s := c.course(ref); s != nil {
			return courseDoc{s.Title, s.Text, s.Level, s.Icon, list(s.Requires)}
		}
	case kindUnit:
		if u := c.unit(ref); u != nil {
			d := unitDoc{Title: u.Title, Description: u.Description, Color: u.Color, Requires: list(u.Requires), Lessons: []string{}}
			for _, l := range u.Lessons {
				if l.Kind == "checkpoint" {
					d.Checkpoint = true
				} else {
					d.Lessons = append(d.Lessons, l.ID)
				}
			}
			for _, s := range c.stage {
				if slices.Contains(s.Units, ref) {
					d.Course = s.ID
				}
			}
			return d
		}
	case kindLesson:
		if u, l := c.step(ref); l != nil && c.Course.Content[ref] != nil {
			return lessonDoc{l.Title, u.ID, *c.Course.Content[ref]}
		}
	case kindPyLesson:
		if raw := c.Py.Lessons[ref]; raw != nil {
			var m map[string]json.RawMessage
			_ = json.Unmarshal(raw, &m)
			for _, k := range pyLessonFixed {
				delete(m, k)
			}
			return m
		}
	case kindBadge:
		for _, b := range c.Course.Badges {
			if b.ID == ref && !b.hidden {
				return badgeDoc{b.Title, b.Description, b.Icon, b.Color, b.Metric, b.Target}
			}
		}
	}
	return nil
}

func list(s []string) []string { return append([]string{}, s...) }

func taskDocOf(c *PracticeChallenge, practice bool) taskDoc {
	d := taskDoc{Title: c.Title, Difficulty: c.Difficulty, Description: c.Description, Requirements: list(c.Requirements), Examples: append([]PracticeExample{}, c.Examples...),
		Constraints: list(c.Constraints), Starter: c.Starter, Hints: list(c.Hints), Solution: c.Solution, Setup: c.Setup, TimeLimit: c.TimeLimit, Stdin: c.Stdin}
	if practice {
		d.Category, d.Kind = c.Category, c.Kind
	}
	d.Helpers, d.Tests, _ = readTests(c.TestsCode, c.Setup)
	n := 0
	for i := range d.Tests {
		t := &d.Tests[i]
		if t.Hidden || n >= len(c.SampleTests) {
			continue
		}
		s := c.SampleTests[n]
		n++
		if s.Call != t.Call {
			t.ShownCall = s.Call
		}
		if s.Expected != nil && *s.Expected != t.Expected {
			t.ShownExpected = *s.Expected
		}
	}
	if len(c.Project) > 0 && string(c.Project) != "null" {
		var p projectDoc
		if json.Unmarshal(c.Project, &p) == nil {
			d.Project = &p
		}
	}
	return d
}

// ---------- Laying one edit over ----------

const maxTests = 100

var errGone = errors.New("there is nothing with this name")

func (c *Content) put(kind, ref string, raw json.RawMessage) error {
	switch kind {
	case kindChallenge, kindProject, kindPyTask:
		return c.putTask(kind, ref, raw)
	case kindCourse:
		return c.putCourse(ref, raw)
	case kindUnit:
		return c.putUnit(ref, raw)
	case kindLesson:
		return c.putLesson(ref, raw)
	case kindPyLesson:
		return c.putPyLesson(ref, raw)
	case kindBadge:
		return c.putBadge(ref, raw)
	}
	return errGone
}

func (c *Content) hide(kind, ref string) error {
	switch kind {
	case kindChallenge:
		c.Practice.Challenges = slices.DeleteFunc(c.Practice.Challenges, func(x *PracticeChallenge) bool { return x.ID == ref })
	case kindProject:
		if ref == CapstoneID {
			return errors.New("the capstone project can't be hidden: a badge and the last world need it")
		}
		delete(c.Projects, ref)
	case kindLesson:
		if u, _ := c.step(ref); u != nil {
			u.Lessons = slices.DeleteFunc(u.Lessons, func(l PathLesson) bool { return l.ID == ref })
		}
		delete(c.Course.Content, ref)
	case kindUnit:
		u := c.unit(ref)
		if u == nil {
			return nil // it was never published
		}
		if !strings.HasPrefix(ref, "u-") {
			return errors.New("the built-in units and courses can't be hidden: others build on them. Hide lessons instead")
		}
		c.units = slices.DeleteFunc(c.units, func(u Unit) bool { return u.ID == ref })
		c.leaveCourses(ref)
		for i := range c.units {
			c.units[i].Requires = without(c.units[i].Requires, ref)
		}
	case kindCourse:
		if !strings.HasPrefix(ref, "c-") {
			return errors.New("the built-in units and courses can't be hidden: others build on them. Hide lessons instead")
		}
		c.stage = slices.DeleteFunc(c.stage, func(s PathStage) bool { return s.ID == ref })
		for i := range c.stage {
			c.stage[i].Requires = without(c.stage[i].Requires, ref)
		}
	case kindBadge:
		for i := range c.Course.Badges {
			if c.Course.Badges[i].ID == ref {
				c.Course.Badges[i].hidden = true
			}
		}
	default:
		return errors.New("the Python course needs all its lessons and tasks, so they can't be hidden")
	}
	return nil
}

func without(ids []string, id string) []string {
	return slices.DeleteFunc(list(ids), func(x string) bool { return x == id })
}

func (c *Content) leaveCourses(unit string) {
	for i := range c.stage {
		c.stage[i].Units = without(c.stage[i].Units, unit)
	}
}

func fits(name, s string, most int) error {
	if strings.TrimSpace(s) == "" {
		return fmt.Errorf("%s is empty", name)
	}
	return within(name, s, most)
}

func within(name, s string, most int) error {
	if utf8.RuneCountInString(s) > most {
		return fmt.Errorf("%s is too long: at most %d characters", name, most)
	}
	return nil
}

func allFit(name string, items []string, least, most, size int) error {
	if len(items) < least || len(items) > most {
		return fmt.Errorf("%s: write between %d and %d", name, least, most)
	}
	for _, s := range items {
		if err := fits(name, s, size); err != nil {
			return err
		}
	}
	return nil
}

func (c *Content) putTask(kind, ref string, raw json.RawMessage) error {
	var d taskDoc
	if err := decodeDoc(raw, &d); err != nil {
		return err
	}
	old := map[string]*PracticeChallenge{}
	switch kind {
	case kindProject:
		old = c.Projects
	case kindPyTask:
		old = c.Py.Tasks
	default:
		for _, x := range c.Practice.Challenges {
			old[x.ID] = x
		}
	}
	t := &PracticeChallenge{ID: ref}
	was := old[ref]
	if was != nil {
		cp := *was
		t = &cp
	} else if kind == kindPyTask {
		return errGone
	}
	if d.TimeLimit == 0 {
		d.TimeLimit = 5
	}
	err := errors.Join(fits("Title", d.Title, 80), fits("Description", d.Description, 6000), within("Starter code", d.Starter, 10_000), fits("Solution", d.Solution, 20_000),
		allFit("Requirements", d.Requirements, 0, 30, 2000), allFit("Rules", d.Constraints, 0, 12, 600), allFit("Hints", d.Hints, 0, 6, 1000), within("Helper code", d.Helpers, 20_000))
	if err != nil {
		return firstLine(err)
	}
	if practiceXP[d.Difficulty] == 0 {
		return errors.New("choose a difficulty")
	}
	if d.TimeLimit < 1 || d.TimeLimit > 10 {
		return errors.New("the time limit is between 1 and 10 seconds")
	}
	if len(d.Examples) > 6 {
		return errors.New("write 6 examples at most")
	}
	visible, hidden := 0, 0
	names := map[string]bool{}
	for i, x := range d.Tests {
		if strings.TrimSpace(x.Name) == "" || strings.TrimSpace(x.Call) == "" || strings.TrimSpace(x.Expected) == "" && strings.TrimSpace(x.Raises) == "" {
			return fmt.Errorf("test %d needs a name, a call and the right answer", i+1)
		}
		if kind != kindPyTask && names[x.Name] {
			return fmt.Errorf("two tests are named %s", x.Name)
		}
		names[x.Name] = true
		if x.Hidden {
			hidden++
		} else {
			visible++
		}
	}
	if visible == 0 || len(d.Tests) > maxTests || hidden == 0 && kind != kindPyTask {
		return fmt.Errorf("write %d tests at most, with one or more that learners see and one or more hidden", maxTests)
	}
	if err := testsReadBack(d.Tests); err != nil {
		return err
	}
	t.Title, t.Difficulty, t.Description, t.Requirements, t.Examples, t.Constraints = strings.TrimSpace(d.Title), d.Difficulty, d.Description, list(d.Requirements), d.Examples, list(d.Constraints)
	t.Starter, t.Hints, t.Solution, t.Setup, t.TimeLimit, t.Stdin = d.Starter, list(d.Hints), d.Solution, d.Setup, d.TimeLimit, d.Stdin
	if t.Examples == nil {
		t.Examples = []PracticeExample{}
	}
	t.TestsCode, t.HiddenCount, t.SampleTests = writeTests(d.Setup, d.Helpers, d.Tests, false), hidden, nil
	for _, x := range d.Tests {
		if x.Hidden {
			continue
		}
		s := PracticeTest{Name: x.Name, Call: x.Call, MaxMs: x.MaxMs}
		if x.ShownCall != "" {
			s.Call = x.ShownCall
		}
		if want := x.Expected; x.Raises != "" {
			s.Raises = &x.Raises
		} else {
			if x.ShownExpected != "" {
				want = x.ShownExpected
			}
			s.Expected = &want
		}
		t.SampleTests = append(t.SampleTests, s)
	}
	switch kind {
	case kindChallenge:
		if practiceKinds[d.Kind] == "" || !slices.ContainsFunc(c.Practice.Categories, func(x PracticeCategory) bool { return x.ID == d.Category }) {
			return errors.New("choose a topic and a type")
		}
		t.Category, t.Kind, t.XP = d.Category, d.Kind, practiceXP[d.Difficulty]
		if was == nil {
			for _, x := range c.Practice.Challenges {
				t.Position = max(t.Position, x.Position+1)
			}
			c.Practice.Challenges = append(c.Practice.Challenges, t)
		} else {
			c.Practice.Challenges[slices.Index(c.Practice.Challenges, was)] = t
		}
	case kindProject:
		p := d.Project
		if p == nil {
			return errors.New("the project needs a plan")
		}
		err := errors.Join(fits("Short text", p.Text, 300), within("Area", p.Area, 60), allFit("Objectives", p.Objectives, 1, 10, 600), allFit("Features", p.Features, 1, 10, 600),
			allFit("Steps", p.Steps, 1, 15, 1000), fits("Expected output", p.Expected, 4000), allFit("What to test", p.Testing, 1, 10, 600), allFit("Assessment", p.Assessment, 1, 10, 600))
		if err != nil {
			return firstLine(err)
		}
		if p.Hours < 1 || p.Hours > 100 {
			return errors.New("the project takes between 1 and 100 hours")
		}
		p.Needs = slices.DeleteFunc(list(p.Needs), func(u string) bool { return c.unit(u) == nil })
		t.Project, _ = json.Marshal(p)
		t.Category, t.Kind, t.XP = projectCategory, projectCategory, projectXP[d.Difficulty]
		if was == nil {
			for _, x := range c.Projects {
				if x.ID != CapstoneID {
					t.Position = max(t.Position, x.Position+1)
				}
			}
		}
		c.Projects[ref] = t
	default:
		c.Py.Tasks[ref] = t
	}
	return nil
}

func firstLine(err error) error {
	s, _, _ := strings.Cut(err.Error(), "\n")
	return errors.New(s)
}

var (
	pathLevels = []string{"Beginner", "Intermediate", "Advanced"}
	unitColors = []string{"green", "blue", "orange", "red", "yellow"}
	iconRe     = regexp.MustCompile(`^[a-zA-Z]{2,20}$`)
)

func (c *Content) putCourse(ref string, raw json.RawMessage) error {
	var d courseDoc
	if err := decodeDoc(raw, &d); err != nil {
		return err
	}
	if err := errors.Join(fits("Title", d.Title, 60), fits("Description", d.Text, 300)); err != nil {
		return firstLine(err)
	}
	if !slices.Contains(pathLevels, d.Level) || !iconRe.MatchString(d.Icon) {
		return errors.New("choose a level and a picture")
	}
	s := c.course(ref)
	if s == nil {
		at := slices.IndexFunc(c.stage, func(s PathStage) bool { return s.ID == "projects" })
		if at < 0 {
			at = len(c.stage)
		}
		c.stage = slices.Insert(c.stage, at, PathStage{ID: ref, Units: []string{}, Practice: []string{}, Topics: []PathTopic{}})
		s = &c.stage[at]
	}
	for i := range c.stage { // only courses that come before it, so there are no circles
		if c.stage[i].ID == ref {
			d.Requires = slices.DeleteFunc(list(d.Requires), func(r string) bool { return c.course(r) == nil }) // hidden since
			for _, r := range d.Requires {
				if !slices.ContainsFunc(c.stage[:i], func(s PathStage) bool { return s.ID == r }) {
					return errors.New("a course can only build on courses that come before it")
				}
			}
		}
	}
	s.Title, s.Text, s.Level, s.Icon, s.Requires = strings.TrimSpace(d.Title), d.Text, d.Level, d.Icon, list(d.Requires)
	return nil
}

func (c *Content) putUnit(ref string, raw json.RawMessage) error {
	var d unitDoc
	if err := decodeDoc(raw, &d); err != nil {
		return err
	}
	if err := errors.Join(fits("Title", d.Title, 60), fits("Description", d.Description, 300)); err != nil {
		return firstLine(err)
	}
	if !slices.Contains(unitColors, d.Color) {
		return errors.New("choose a colour")
	}
	if s := c.course(d.Course); s == nil || s.ID == "projects" {
		return errors.New("choose a course for this unit, and publish that course first")
	}
	u := c.unit(ref)
	if u == nil {
		n, err := strconv.Atoi(strings.TrimPrefix(ref, "u-"))
		if err != nil {
			return errGone
		}
		c.units = append(c.units, Unit{ID: ref, Number: n})
		u = &c.units[len(c.units)-1]
		if d.Checkpoint {
			u.Lessons = append(u.Lessons, PathLesson{ID: ref + "-x", Kind: "checkpoint", Title: fmt.Sprintf("Unit %d checkpoint", n), XP: 20})
		}
	}
	d.Requires = slices.DeleteFunc(list(d.Requires), func(r string) bool { return c.unit(r) == nil }) // hidden since
	for _, r := range d.Requires {
		if x := c.unit(r); x.Number >= u.Number {
			return errors.New("a unit can only need units that come before it")
		}
	}
	u.Title, u.Description, u.Color, u.Requires = strings.TrimSpace(d.Title), d.Description, d.Color, list(d.Requires)
	if s := c.course(d.Course); !slices.Contains(s.Units, ref) {
		c.leaveCourses(ref)
		s.Units = append(s.Units, ref)
	}
	c.order[ref] = d.Lessons
	return nil
}

// answerable checks what validate leaves to the writer: every right word of a
// gap can be chosen, and no choice is empty.
func answerable(exercises []Exercise) error {
	for i, e := range exercises {
		for _, a := range e.Answers {
			if !slices.Contains(e.Bank, a) {
				return fmt.Errorf("exercise %d: add %q to the words to choose from", i+1, a)
			}
		}
		parts := []string{}
		if e.Type == "choice" { // elsewhere nothing at all can be the right answer
			parts = append(parts, e.Options...)
		}
		for _, p := range e.Pairs {
			parts = append(parts, p[0], p[1])
		}
		if slices.ContainsFunc(parts, func(s string) bool { return s == "" }) {
			return fmt.Errorf("exercise %d: one of the answers is empty", i+1)
		}
	}
	return nil
}

func (c *Content) putLesson(ref string, raw json.RawMessage) error {
	var d lessonDoc
	if err := decodeDoc(raw, &d); err != nil {
		return err
	}
	if err := errors.Join(fits("Title", d.Title, 80), fits("Objective", d.Objective, 300), allFit("Explanation", d.Explain, 1, 10, 3000), within("Example", d.Example, 4000)); err != nil {
		return firstLine(err)
	}
	if len(d.Exercises) > 20 {
		return errors.New("write 20 exercises at most")
	}
	if err := errors.Join(d.validate(), answerable(d.Exercises)); err != nil {
		return firstLine(err)
	}
	_, l := c.step(ref)
	if l == nil {
		u := c.unit(d.Unit)
		if u == nil {
			return errors.New("choose a unit for this lesson, and publish that unit first")
		}
		if !slices.ContainsFunc(d.Exercises, func(e Exercise) bool { return e.Type != "write" }) {
			return errors.New("add an exercise that isn't “Write code”: the unit's checkpoint needs one")
		}
		u.Lessons = append(u.Lessons, PathLesson{ID: ref, Kind: "lesson", Title: strings.TrimSpace(d.Title), XP: XPLesson})
	} else {
		l.Title = strings.TrimSpace(d.Title)
	}
	lc := d.LessonContent
	c.Course.Content[ref] = &lc
	return nil
}

// These belong to the build of the Python course and aren't edited.
var pyLessonFixed = []string{"id", "module", "number", "taskIds", "challengeId"}

func (c *Content) putPyLesson(ref string, raw json.RawMessage) error {
	was := c.Py.Lessons[ref]
	if was == nil {
		return errGone
	}
	var d pyLessonDoc
	if err := decodeDoc(raw, &d); err != nil {
		return err
	}
	if err := errors.Join(fits("Title", d.Title, 80), allFit("Objectives", d.Objectives, 1, 12, 400), fits("Introduction", d.Intro, 4000), fits("Definition", d.Definition, 4000),
		fits("Why it matters", d.Why, 6000), fits("How it works", d.How, 6000), allFit("Summary", d.Summary, 1, 15, 800), allFit("Best practices", d.Best, 1, 15, 800)); err != nil {
		return firstLine(err)
	}
	if d.Minutes < 1 || d.Minutes > 600 || len(d.Explanation) == 0 || len(d.Examples) == 0 {
		return errors.New("the lesson needs its minutes, an explanation and examples")
	}
	for _, r := range d.Comparison.Rows {
		if len(r) != len(d.Comparison.Columns) {
			return errors.New("each row of the comparison needs one cell per column")
		}
	}
	if len(d.Quiz) < 5 || len(d.Quiz) > 25 {
		return errors.New("the quiz needs between 5 and 25 questions")
	}
	lc := LessonContent{Objective: "x", Explain: []string{"x"}}
	used := map[string]bool{}
	for _, q := range d.Quiz {
		lc.Exercises = append(lc.Exercises, q.Exercise)
		used[q.ID] = true
	}
	if err := errors.Join(lc.validate(), answerable(lc.Exercises)); err != nil {
		return firstLine(err)
	}
	for i := range d.Quiz {
		q := &d.Quiz[i]
		q.Solution = "" // it is only for the check; learners get this lesson as it is
		for n := len(d.Quiz) + 1; q.ID == ""; n++ {
			if id := fmt.Sprintf("%s-q%d", ref, n); !used[id] {
				q.ID, used[id] = id, true
			}
		}
	}
	var m, fixed map[string]json.RawMessage
	b, err := json.Marshal(d)
	if err != nil {
		return err
	}
	_ = json.Unmarshal(b, &m)
	_ = json.Unmarshal(was, &fixed)
	for _, k := range pyLessonFixed {
		m[k] = fixed[k]
	}
	if b, err = json.Marshal(m); err != nil {
		return err
	}
	var l pyLesson
	if err := json.Unmarshal(b, &l); err != nil {
		return err
	}
	c.Py.Lessons[ref], c.Py.lessons[ref] = b, &l
	return c.Py.retitle(ref, l.Title, d.Minutes)
}

// retitle puts a lesson's new title and length into the course outline too.
func (pc *PyCourse) retitle(id, title string, minutes int) error {
	var o map[string]any
	if err := json.Unmarshal(pc.Outline, &o); err != nil {
		return err
	}
	modules, _ := o["modules"].([]any)
	for _, m := range modules {
		lessons, _ := m.(map[string]any)["lessons"].([]any)
		for _, x := range lessons {
			if l, _ := x.(map[string]any); l["id"] == id {
				l["title"], l["minutes"] = title, minutes
			}
		}
	}
	b, err := json.Marshal(o)
	if err != nil {
		return err
	}
	var parsed struct {
		Modules []*pyModule `json:"modules"`
	}
	if err := json.Unmarshal(b, &parsed); err != nil {
		return err
	}
	pc.Outline, pc.Modules, pc.module = b, parsed.Modules, map[string]*pyModule{}
	for _, m := range pc.Modules {
		pc.module[m.ID] = m
	}
	return nil
}

func (c *Content) putBadge(ref string, raw json.RawMessage) error {
	var d badgeDoc
	if err := decodeDoc(raw, &d); err != nil {
		return err
	}
	if err := errors.Join(fits("Title", d.Title, 40), fits("Description", d.Description, 120)); err != nil {
		return firstLine(err)
	}
	if badgeMetrics[d.Metric].value == nil || d.Target < 1 || d.Target > 1_000_000 {
		return errors.New("choose what to count, and a number of 1 or more")
	}
	if !slices.Contains(unitColors, d.Color) || !iconRe.MatchString(d.Icon) {
		return errors.New("choose a picture and a colour")
	}
	b := badgeDef{Badge{ID: ref, Title: strings.TrimSpace(d.Title), Description: d.Description, Icon: d.Icon, Color: d.Color}, d.Metric, d.Target, false}
	if i := slices.IndexFunc(c.Course.Badges, func(x badgeDef) bool { return x.ID == ref }); i >= 0 {
		c.Course.Badges[i] = b
	} else {
		c.Course.Badges = append(c.Course.Badges, b)
	}
	return nil
}
