package main

import (
	"context"
	"fmt"
	"os"
	"testing"
	"time"
)

func TestCourseLoads(t *testing.T) {
	c, err := loadCourse()
	if err != nil {
		t.Fatal(err)
	}
	if len(c.Units) != 19 || len(c.order) != 114 {
		t.Fatalf("want 19 units and 114 steps, got %d and %d", len(c.Units), len(c.order))
	}
	done := map[string]bool{}
	if c.Next(done) != "u1-l1" || !c.Unlocked("u1-l1", done) || c.Unlocked("u1-l2", done) {
		t.Fatal("only the first lesson should be open at the start")
	}
	done["u1-l1"] = true
	if c.Next(done) != "u1-l2" || !c.Unlocked("u1-l1", done) {
		t.Fatal("finished lessons stay open and the next one opens")
	}
}

func TestPrerequisites(t *testing.T) {
	c, err := loadCourse()
	if err != nil {
		t.Fatal(err)
	}
	done := map[string]bool{}
	finish := func(ids ...string) {
		for _, id := range ids {
			for _, l := range c.units[id].Lessons {
				done[l.ID] = true
			}
		}
	}
	finish("u1", "u2", "u3", "u4", "u5")
	if got := c.Open(done); len(got) != 1 || got[0] != "u6-l1" {
		t.Fatalf("after unit 5 only functions should be open, got %v", got)
	}
	finish("u6")
	for _, id := range []string{"u7-l1", "u8-l1", "u9-l1", "u10-l1", "u14-l1"} {
		if !c.Unlocked(id, done) {
			t.Errorf("%s should open after functions", id)
		}
	}
	if c.Unlocked("u11-l1", done) || c.Unlocked("u9-l2", done) || c.Unlocked("nope", done) {
		t.Error("machine learning needs maths and data science, and steps open in order")
	}
	// Someone who chose maths continues there, not at the first open unit.
	done["u9-l1"] = true
	if got := c.Next(done); got != "u9-l2" {
		t.Errorf("next = %s, want u9-l2", got)
	}
	// Every unit can be reached.
	for range c.order {
		if id := c.Next(done); id != "" {
			done[id] = true
		}
	}
	if len(done) != len(c.order) || c.UnitsDone(done) != len(c.Units) {
		t.Errorf("finished %d of %d steps", len(done), len(c.order))
	}
}

func TestLevels(t *testing.T) {
	for _, c := range []struct{ xp, level int }{{0, 1}, {49, 1}, {50, 2}, {149, 2}, {150, 3}, {500, 5}} {
		if got := LevelFor(c.xp); got != c.level {
			t.Errorf("LevelFor(%d) = %d, want %d", c.xp, got, c.level)
		}
	}
}

func days(ds ...Day) map[Day]bool {
	m := map[Day]bool{}
	for _, d := range ds {
		m[d] = true
	}
	return m
}

func TestStreaks(t *testing.T) {
	active := days("2026-12-10", "2026-12-11", "2026-12-12", "2026-12-14", "2026-12-15")
	// Today (16th) not practised yet: the streak counts back from yesterday and stops at the gap on the 13th.
	if n, today := Streak(active, nil, "2026-12-16"); n != 2 || today {
		t.Errorf("streak = %d, activeToday = %v; want 2, false", n, today)
	}
	// A freeze on the 13th bridges the gap without adding a day.
	if n, _ := Streak(active, days("2026-12-13"), "2026-12-16"); n != 5 {
		t.Errorf("streak with freeze = %d, want 5", n)
	}
	if n := LongestStreak(active, nil); n != 3 {
		t.Errorf("longest = %d, want 3", n)
	}
	if n, _ := Streak(active, nil, "2026-12-18"); n != 0 {
		t.Errorf("streak after two missed days = %d, want 0", n)
	}
}

func TestFreezesNeeded(t *testing.T) {
	if got := FreezesNeeded("2026-12-14", "2026-12-16", 1, nil); len(got) != 1 || got[0] != "2026-12-15" {
		t.Errorf("one missed day, one freeze: got %v", got)
	}
	if got := FreezesNeeded("2026-12-13", "2026-12-16", 1, nil); got != nil {
		t.Errorf("two missed days, one freeze: want nil, got %v", got)
	}
	if got := FreezesNeeded("2026-12-15", "2026-12-16", 1, nil); got != nil {
		t.Errorf("no gap: want nil, got %v", got)
	}
}

func TestMissionsAndWeeks(t *testing.T) {
	m := Missions("2026-12-16", DayCounts{Lessons: 3})
	if len(m) != 3 || !m[0].Done || m[0].Progress != m[0].Target || m[1].Done || m[2].ID != "quiz" {
		t.Fatalf("missions: %+v", m)
	}
	if Missions("2026-12-17", DayCounts{})[1].ID == m[1].ID {
		t.Error("the second mission should change from day to day")
	}
	if weekStart("2026-12-16") != "2026-12-14" || weekStart("2026-12-14") != "2026-12-14" || weekStart("2026-12-20") != "2026-12-14" {
		t.Error("weeks start on Monday")
	}
}

func TestMissionsAreDifferent(t *testing.T) {
	seen := map[string]bool{}
	start := time.Date(2026, 12, 27, 0, 0, 0, 0, time.UTC)
	for i := range 6 {
		day, icons := start.AddDate(0, 0, i).Format(dayFmt), map[string]bool{}
		for _, m := range Missions(day, DayCounts{}) {
			icons[m.Icon], seen[m.ID] = true, true
		}
		if len(icons) != 3 {
			t.Errorf("%s: two missions of the same kind", day)
		}
	}
	if len(seen) != len(learnMissions)+len(practiceMissions)+1 {
		t.Errorf("only %d of the missions ever appear", len(seen))
	}
}

// The whole flow against PostgreSQL: complete lessons, earn XP, missions,
// badges, the weekly goal, and keep a streak with a freeze.
func TestAcademyFlow(t *testing.T) {
	loadDotEnv(".env")
	if os.Getenv("TEST_DATABASE_URL") == "" {
		t.Skip("TEST_DATABASE_URL not set")
	}
	pg := testStore(t, "").(*PGStore)
	c, err := loadCourse()
	if err != nil {
		t.Fatal(err)
	}
	loc := time.UTC
	me := "academy-learner-1"

	if _, err := pg.CompleteLesson(c, me, "u1-l2", 0, 0, loc); err != ErrLocked {
		t.Fatalf("second lesson before the first: want ErrLocked, got %v", err)
	}
	res, err := pg.CompleteLesson(c, me, "u1-l1", 4, 5, loc)
	if err != nil {
		t.Fatal(err)
	}
	// 10 for the lesson + 4 × 5 for exercises, and 30 for each mission that
	// this finished; which ones there are depends on the day.
	if res.Earned.XP != 30+30*len(res.Earned.Missions) {
		t.Fatalf("first lesson earned %+v", res.Earned)
	}
	paid := map[string]bool{}
	for _, m := range res.Earned.Missions {
		paid[m.ID] = true
	}
	if !hasBadge(res.Earned.Badges, "first-lesson") {
		t.Errorf("badges: %+v", res.Earned.Badges)
	}
	s := res.Summary
	if s.Current != "u1-l2" || s.LessonsDone != 1 || s.Streak.Current != 1 || !s.Streak.ActiveToday || s.DailyGoal.Today != 30 {
		t.Errorf("summary after one lesson: current %s, done %d, streak %+v, goal %+v", s.Current, s.LessonsDone, s.Streak, s.DailyGoal)
	}
	// Replaying a lesson pays the lesson XP again, but missions only once.
	res, err = pg.CompleteLesson(c, me, "u1-l1", 0, 5, loc)
	if err != nil {
		t.Fatal(err)
	}
	for _, m := range res.Earned.Missions {
		if paid[m.ID] {
			t.Errorf("mission %s paid out twice", m.ID)
		}
	}

	// Finish unit 1: lessons 2-4, the challenge (+20, once) and the checkpoint.
	for _, id := range []string{"u1-l2", "u1-l3", "u1-l4", "u1-c", "u1-x"} {
		if res, err = pg.CompleteLesson(c, me, id, 5, 5, loc); err != nil {
			t.Fatalf("%s: %v", id, err)
		}
	}
	s = res.Summary
	if s.UnitsDone != 1 || s.Current != "u2-l1" || !s.Weekly.Done {
		t.Errorf("after unit 1: units %d, current %s, weekly %+v", s.UnitsDone, s.Current, s.Weekly)
	}
	for _, b := range []string{"unit-1", "checkpoint", "challenger", "xp-100"} {
		if !earned(s.Badges, b) {
			t.Errorf("badge %s not earned", b)
		}
	}
	xpBefore := s.XP
	if res, err = pg.CompleteLesson(c, me, "u1-c", 0, 0, loc); err != nil || res.Earned.XP != 0 {
		t.Errorf("a challenge pays XP once: earned %d, err %v", res.Earned.XP, err)
	}

	// Streak freeze: pretend the learner practised on the two days before
	// yesterday, then skipped yesterday. Today's first lesson uses the freeze.
	cx := context.Background()
	today := dayOf(time.Now(), loc)
	other := "academy-learner-2"
	if _, err := pg.CompleteLesson(c, other, "u1-l1", 0, 0, loc); err != nil {
		t.Fatal(err)
	}
	if _, err := pg.pool.Exec(cx, `UPDATE xp_events SET day = $2 WHERE learner_id = $1`, other, dayT(addDays(today, -2))); err != nil {
		t.Fatal(err)
	}
	if _, err := pg.pool.Exec(cx, `INSERT INTO xp_events (learner_id, amount, reason, day) VALUES ($1, 10, 'lesson', $2)`, other, dayT(addDays(today, -3))); err != nil {
		t.Fatal(err)
	}
	res, err = pg.CompleteLesson(c, other, "u1-l2", 0, 0, loc)
	if err != nil {
		t.Fatal(err)
	}
	if res.Earned.FreezesUsed != 1 || res.Summary.Streak.Current != 3 || res.Summary.Streak.Freezes != 0 {
		t.Errorf("freeze: used %d, streak %+v", res.Earned.FreezesUsed, res.Summary.Streak)
	}

	top, mine, err := pg.WeeklyLeaderboard(me, loc)
	if err != nil {
		t.Fatal(err)
	}
	if len(top) == 0 || !top[0].Me || mine == nil || mine.WeekXP != xpBefore {
		t.Errorf("leaderboard: %+v, mine %+v, want %d XP", top, mine, xpBefore)
	}
	fmt.Fprintf(os.Stderr, "academy flow: %d XP, level %d\n", xpBefore, LevelFor(xpBefore))
}

func hasBadge(bs []Badge, id string) bool {
	for _, b := range bs {
		if b.ID == id {
			return true
		}
	}
	return false
}

func earned(bs []Badge, id string) bool {
	for _, b := range bs {
		if b.ID == id && b.EarnedAt != nil {
			return true
		}
	}
	return false
}

func TestLessonContent(t *testing.T) {
	c, err := loadCourse()
	if err != nil {
		t.Fatal(err)
	}
	for _, id := range []string{"u1-l1", "u1-c", "u1-x", "u3-l4", "u3-x", "u6-c", "u6-x", "u9-c", "u9-x"} {
		if !c.lessons[id].Ready {
			t.Errorf("%s should be ready", id)
		}
	}
	for id, l := range c.lessons {
		if !l.Ready {
			t.Errorf("%s has no content", id)
		}
	}
	s, ok := c.Screen("u2-l2")
	if !ok || len(s.Exercises) == 0 || s.Unit.Number != 2 {
		t.Fatalf("screen u2-l2: %+v", s)
	}
	for _, e := range s.Exercises {
		if e.Solution != "" {
			t.Error("solutions must not be sent")
		}
	}
	if c.Content["u2-l2"].Exercises[len(c.Content["u2-l2"].Exercises)-1].Solution == "" {
		t.Error("Screen must not clear the stored solution")
	}
	cp, ok := c.Screen("u1-x")
	if !ok || len(cp.Exercises) != 8 {
		t.Fatalf("checkpoint should have 8 exercises, got %d", len(cp.Exercises))
	}
	for _, e := range cp.Exercises {
		if e.Type == "write" {
			t.Error("checkpoints take no write exercises")
		}
	}
}

func TestHeartsRefill(t *testing.T) {
	t0 := time.Date(2026, 12, 16, 12, 0, 0, 0, time.UTC)
	if n, _, h := HeartsNow(5, t0, t0); n != 5 || h.NextAt != nil {
		t.Errorf("full: %d %+v", n, h)
	}
	n, clock, h := HeartsNow(2, t0, t0.Add(65*time.Minute))
	if n != 4 || !clock.Equal(t0.Add(time.Hour)) || !h.NextAt.Equal(t0.Add(90*time.Minute)) {
		t.Errorf("two refills after 65 min: n %d, clock %v, next %v", n, clock, h.NextAt)
	}
	if n, _, h := HeartsNow(0, t0, t0.Add(10*time.Hour)); n != 5 || h.NextAt != nil {
		t.Errorf("long wait refills fully: %d", n)
	}
}

func TestHeartsFlow(t *testing.T) {
	loadDotEnv(".env")
	if os.Getenv("TEST_DATABASE_URL") == "" {
		t.Skip("TEST_DATABASE_URL not set")
	}
	pg := testStore(t, "").(*PGStore)
	c, _ := loadCourse()
	me := "hearts-learner"
	if _, err := pg.LessonScreen(c, me, "u1-l2"); err != ErrLocked {
		t.Fatalf("locked lesson: %v", err)
	}
	if _, err := pg.LessonScreen(c, me, "u99-l1"); err != ErrNotFound {
		t.Fatalf("unwritten lesson: %v", err)
	}
	for i := 4; i >= 0; i-- {
		h, err := pg.LoseHeart(c, me, "u1-l1")
		if err != nil || h.Count != i {
			t.Fatalf("lose to %d: %+v %v", i, h, err)
		}
	}
	if _, err := pg.LoseHeart(c, me, "u1-l1"); err != ErrNoHearts {
		t.Fatalf("at zero: %v", err)
	}
	if _, err := pg.CompleteLesson(c, me, "u1-l1", 3, 8, time.UTC); err != nil {
		t.Fatal(err)
	}
	// Practising a finished lesson: wrong answers are free, finishing restores a heart.
	if h, err := pg.LoseHeart(c, me, "u1-l1"); err != nil || h.Count != 0 {
		t.Fatalf("review should cost nothing: %+v %v", h, err)
	}
	res, err := pg.CompleteLesson(c, me, "u1-l1", 8, 8, time.UTC)
	if err != nil || res.Summary.Hearts.Count != 1 {
		t.Fatalf("review restores a heart: %+v %v", res.Summary.Hearts, err)
	}
	s, err := pg.LessonScreen(c, me, "u1-l1")
	if err != nil || !s.Review || s.Hearts.Count != 1 {
		t.Fatalf("screen: review %v hearts %+v err %v", s.Review, s.Hearts, err)
	}
}
