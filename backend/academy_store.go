package main

import (
	"context"
	"errors"
	"fmt"
	"time"

	"github.com/jackc/pgx/v5"
)

var ErrLocked = errors.New("this lesson is locked: finish the ones before it first")

// ---------- Course content in the database ----------

func (s *PGStore) SeedCourse(c *Course) error {
	cx, cancel := context.WithTimeout(context.Background(), 30*time.Second)
	defer cancel()
	return pgx.BeginFunc(cx, s.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `DELETE FROM academy_units`); err != nil {
			return err
		}
		b := &pgx.Batch{}
		for _, u := range c.Units {
			b.Queue(`INSERT INTO academy_units (id, number, title, description, color) VALUES ($1, $2, $3, $4, $5)`,
				u.ID, u.Number, u.Title, u.Description, u.Color)
			for i, l := range u.Lessons {
				b.Queue(`INSERT INTO academy_lessons (id, unit_id, position, kind, title, xp) VALUES ($1, $2, $3, $4, $5, $6)`,
					l.ID, u.ID, i, l.Kind, l.Title, l.XP)
			}
		}
		for id, lc := range c.Content {
			b.Queue(`INSERT INTO academy_content (lesson_id, body) VALUES ($1, $2)`, id, lc)
		}
		return tx.SendBatch(cx, b).Close()
	})
}

func (s *PGStore) HasCourse() (bool, error) {
	cx, cancel := ctx()
	defer cancel()
	var n int
	err := s.pool.QueryRow(cx, `SELECT count(*) FROM academy_units`).Scan(&n)
	return n > 0, err
}

func (s *PGStore) LoadCourse() (*Course, error) {
	cx, cancel := ctx()
	defer cancel()
	rows, err := s.pool.Query(cx, `SELECT id, number, title, description, color FROM academy_units ORDER BY number`)
	if err != nil {
		return nil, err
	}
	c := &Course{}
	var u Unit
	if _, err := pgx.ForEachRow(rows, []any{&u.ID, &u.Number, &u.Title, &u.Description, &u.Color}, func() error {
		c.Units = append(c.Units, u)
		u = Unit{}
		return nil
	}); err != nil {
		return nil, err
	}
	idx := map[string]int{}
	for i, u := range c.Units {
		idx[u.ID] = i
	}
	rows, err = s.pool.Query(cx, `SELECT unit_id, id, kind, title, xp FROM academy_lessons ORDER BY unit_id, position`)
	if err != nil {
		return nil, err
	}
	var uid string
	var l PathLesson
	if _, err := pgx.ForEachRow(rows, []any{&uid, &l.ID, &l.Kind, &l.Title, &l.XP}, func() error {
		if i, ok := idx[uid]; ok {
			c.Units[i].Lessons = append(c.Units[i].Lessons, l)
		}
		return nil
	}); err != nil {
		return nil, err
	}
	if len(c.Units) == 0 {
		return nil, fmt.Errorf("the database has no academy course; run with -seed-content")
	}
	rows, err = s.pool.Query(cx, `SELECT lesson_id, body FROM academy_content`)
	if err != nil {
		return nil, err
	}
	c.Content = map[string]*LessonContent{}
	var lc *LessonContent
	if _, err := pgx.ForEachRow(rows, []any{&uid, &lc}, func() error {
		c.Content[uid] = lc
		lc = nil
		return nil
	}); err != nil {
		return nil, err
	}
	return c, c.index()
}

// ---------- A learner's game state ----------

// academyRaw is everything the rules need, read in one go.
type academyRaw struct {
	nickname       string
	goal, freezes  int
	hearts         int
	heartsAt       time.Time
	done           map[string]bool
	learnXP        map[Day]int // XP from learning, by day
	totalXPByDay   map[Day]int
	active, frozen map[Day]bool
	counts         map[Day]*DayCounts
	totalXP        int
	challenges     int // challenge XP awards
	missions       int // missions completed, ever
	badges         map[string]time.Time
	code           Stats // only the Code* fields
}

func dayT(d Day) time.Time { t, _ := time.Parse(dayFmt, d); return t }

func loadAcademy(c context.Context, q querier, id string) (*academyRaw, error) {
	r := &academyRaw{goal: 30, freezes: 1, hearts: MaxHearts, heartsAt: time.Now(), done: map[string]bool{}, learnXP: map[Day]int{}, totalXPByDay: map[Day]int{},
		active: map[Day]bool{}, frozen: map[Day]bool{}, counts: map[Day]*DayCounts{}, badges: map[string]time.Time{}}
	err := q.QueryRow(c, `SELECT nickname, daily_goal, streak_freezes, hearts, hearts_at FROM learners WHERE id = $1`, id).
		Scan(&r.nickname, &r.goal, &r.freezes, &r.hearts, &r.heartsAt)
	if errors.Is(err, pgx.ErrNoRows) {
		return r, nil
	}
	if err != nil {
		return nil, err
	}
	rows, err := q.Query(c, `SELECT lesson_id FROM lesson_completions WHERE learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	var lid string
	if _, err := pgx.ForEachRow(rows, []any{&lid}, func() error { r.done[lid] = true; return nil }); err != nil {
		return nil, err
	}
	rows, err = q.Query(c, `SELECT day::text, reason, count(*), sum(amount) FROM xp_events WHERE learner_id = $1 GROUP BY day, reason`, id)
	if err != nil {
		return nil, err
	}
	var day Day
	var reason string
	var n, amount int
	if _, err := pgx.ForEachRow(rows, []any{&day, &reason, &n, &amount}, func() error {
		r.totalXP += amount
		r.totalXPByDay[day] += amount
		dc := r.counts[day]
		if dc == nil {
			dc = &DayCounts{}
			r.counts[day] = dc
		}
		switch reason {
		case "lesson":
			dc.Lessons += n
		case "exercise":
			dc.Exercises += amount / XPExercise
		case "challenge":
			dc.Challenges += n
			r.challenges += n
		case "mission":
			r.missions += n
		case "chest":
			r.code.Chests += n
		}
		if reason == "lesson" || reason == "exercise" || reason == "challenge" || reason == "course" {
			dc.LearnXP += amount
			r.learnXP[day] += amount
			r.active[day] = true
		}
		return nil
	}); err != nil {
		return nil, err
	}
	rows, err = q.Query(c, `SELECT day::text FROM mini_quizzes WHERE learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	if _, err := pgx.ForEachRow(rows, []any{&day}, func() error {
		if r.counts[day] == nil {
			r.counts[day] = &DayCounts{}
		}
		r.counts[day].Quizzes = 1
		return nil
	}); err != nil {
		return nil, err
	}
	rows, err = q.Query(c, `SELECT day::text FROM streak_freezes_used WHERE learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	if _, err := pgx.ForEachRow(rows, []any{&day}, func() error { r.frozen[day] = true; return nil }); err != nil {
		return nil, err
	}
	err = q.QueryRow(c, `SELECT count(*) FILTER (WHERE kind = 'quiz' AND passed_at IS NOT NULL),
			count(*) FILTER (WHERE kind = 'module' AND passed_at IS NOT NULL), count(*) FILTER (WHERE kind = 'exam' AND best >= 100)
		FROM course_progress WHERE learner_id = $1`, id).Scan(&r.code.CourseQuizzes, &r.code.CourseModules, &r.code.CoursePerfectExams)
	if err != nil {
		return nil, err
	}
	rows, err = q.Query(c, `SELECT difficulty, kind, category FROM practice_progress WHERE learner_id = $1 AND solved_at IS NOT NULL AND category NOT IN ('course', 'project')`, id)
	if err != nil {
		return nil, err
	}
	var diff, kind, cat string
	perTopic := map[string]int{}
	if _, err := pgx.ForEachRow(rows, []any{&diff, &kind, &cat}, func() error {
		r.code.CodeSolved++
		perTopic[cat]++
		if diff == "hard" {
			r.code.CodeHard++
		}
		switch kind {
		case "fix":
			r.code.CodeFix++
		case "optimize":
			r.code.CodeOptimize++
		}
		return nil
	}); err != nil {
		return nil, err
	}
	err = q.QueryRow(c, `SELECT count(*), count(*) FILTER (WHERE challenge_id = $2) > 0
		FROM practice_progress WHERE learner_id = $1 AND solved_at IS NOT NULL AND kind = 'project'`, id, CapstoneID).Scan(&r.code.Projects, &r.code.Capstone)
	if err != nil {
		return nil, err
	}
	for _, n := range perTopic {
		if n >= 3 {
			r.code.CodeTopics++
		}
	}
	rows, err = q.Query(c, `SELECT badge, earned_at FROM learner_badges WHERE learner_id = $1`, id)
	if err != nil {
		return nil, err
	}
	var at time.Time
	if _, err := pgx.ForEachRow(rows, []any{&lid, &at}, func() error { r.badges[lid] = at.UTC(); return nil }); err != nil {
		return nil, err
	}
	return r, nil
}

func (r *academyRaw) today(d Day) DayCounts {
	if c := r.counts[d]; c != nil {
		return *c
	}
	return DayCounts{}
}

func (r *academyRaw) weekLearnXP(today Day) int {
	n, start := 0, weekStart(today)
	for d, xp := range r.learnXP {
		if d >= start && d <= today {
			n += xp
		}
	}
	return n
}

func (r *academyRaw) stats(c *Course, today Day) Stats {
	streak, _ := Streak(r.active, r.frozen, today)
	st := r.code
	st.XP, st.Challenges, st.Missions, st.Streak, st.UnitsDone = r.totalXP, r.challenges, r.missions, streak, c.UnitsDone(r.done)
	st.MathDone = c.units["u9"] != nil && c.units["u9"].doneIn(r.done)
	for id := range r.done {
		if l := c.lessons[id]; l != nil {
			switch l.Kind {
			case "lesson":
				st.Lessons++
			case "checkpoint":
				st.Checkpoints++
			}
		}
	}
	return st
}

// ---------- Summary for the dashboard, path and profile ----------

type DayXP struct {
	Date   Day  `json:"date"`
	XP     int  `json:"xp"`
	Frozen bool `json:"frozen,omitempty"`
}

type Summary struct {
	Today      Day    `json:"today"`
	Name       string `json:"name"`
	Level      int    `json:"level"`
	XP         int    `json:"xp"`
	LevelStart int    `json:"levelStart"`
	LevelNext  int    `json:"levelNext"`
	Streak     struct {
		Current     int  `json:"current"`
		Longest     int  `json:"longest"`
		ActiveToday bool `json:"activeToday"`
		Freezes     int  `json:"freezes"`
	} `json:"streak"`
	Hearts    Hearts `json:"hearts"`
	DailyGoal struct {
		Target int `json:"target"`
		Today  int `json:"today"`
	} `json:"dailyGoal"`
	Weekly struct {
		Target int  `json:"target"`
		XP     int  `json:"xp"`
		Done   bool `json:"done"`
		Bonus  int  `json:"bonus"`
	} `json:"weekly"`
	Days        []DayXP   `json:"days"` // the last 84 days, oldest first
	Completed   []string  `json:"completed"`
	Current     string    `json:"current"` // next lesson on the path; "" when finished
	Open        []string  `json:"open"`    // every step that can be started now
	LessonsDone int       `json:"lessonsDone"`
	UnitsDone   int       `json:"unitsDone"`
	TotalSteps  int       `json:"totalSteps"`
	Missions    []Mission `json:"missions"`
	Badges      []Badge   `json:"badges"`
}

func buildSummary(r *academyRaw, c *Course, today Day) *Summary {
	s := &Summary{Today: today, Name: displayName(Learner{Nickname: r.nickname}), XP: r.totalXP}
	s.Level = LevelFor(r.totalXP)
	s.LevelStart, s.LevelNext = LevelStart(s.Level), LevelStart(s.Level+1)
	s.Streak.Current, s.Streak.ActiveToday = Streak(r.active, r.frozen, today)
	s.Streak.Longest = max(LongestStreak(r.active, r.frozen), s.Streak.Current)
	s.Streak.Freezes = r.freezes
	_, _, s.Hearts = HeartsNow(r.hearts, r.heartsAt, time.Now())
	s.DailyGoal.Target, s.DailyGoal.Today = r.goal, r.learnXP[today]
	s.Weekly.Target, s.Weekly.XP, s.Weekly.Bonus = r.goal*5, r.weekLearnXP(today), XPWeekly
	s.Weekly.Done = s.Weekly.XP >= s.Weekly.Target
	for i := 83; i >= 0; i-- {
		d := addDays(today, -i)
		s.Days = append(s.Days, DayXP{Date: d, XP: r.totalXPByDay[d], Frozen: r.frozen[d]})
	}
	s.Completed = []string{}
	for _, id := range c.order {
		if r.done[id] {
			s.Completed = append(s.Completed, id)
		}
	}
	s.Current, s.Open = c.Next(r.done), c.Open(r.done)
	s.TotalSteps = len(c.order)
	st := r.stats(c, today)
	s.LessonsDone, s.UnitsDone = len(s.Completed), st.UnitsDone
	s.Missions = Missions(today, r.today(today))
	for _, d := range c.badges() {
		b := d.Badge
		if at, ok := r.badges[b.ID]; ok {
			b.EarnedAt = &at
		} else if d.hidden {
			continue
		}
		s.Badges = append(s.Badges, b)
	}
	return s
}

func (s *PGStore) Summary(c *Course, id string, loc *time.Location) (*Summary, error) {
	cx, cancel := ctx()
	defer cancel()
	r, err := loadAcademy(cx, s.pool, id)
	if err != nil {
		return nil, err
	}
	return buildSummary(r, c, dayOf(time.Now(), loc)), nil
}

// ---------- Recording activity ----------

// Earned is what one action won, for the celebration screen.
type Earned struct {
	XP           int       `json:"xp"`
	Missions     []Mission `json:"missions"`
	Badges       []Badge   `json:"badges"`
	WeeklyGoal   bool      `json:"weeklyGoal"`
	FreezesUsed  int       `json:"freezesUsed"`
	FreezeEarned bool      `json:"freezeEarned"`
	LevelUp      bool      `json:"levelUp"`
	Streak       int       `json:"streak"`
}

type activityResult struct {
	Earned  Earned   `json:"earned"`
	Summary *Summary `json:"summary"`
}

// activity runs fn inside a transaction that also applies the game rules:
// streak freezes before, then missions, the weekly goal, badges and freeze
// rewards after. fn adds XP events for `today`.
func (s *PGStore) activity(c *Course, id string, loc *time.Location, fn func(cx context.Context, tx pgx.Tx, r *academyRaw, today Day) error) (*activityResult, error) {
	cx, cancel := ctx()
	defer cancel()
	now := time.Now()
	today := dayOf(now, loc)
	var out activityResult
	err := pgx.BeginFunc(cx, s.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `INSERT INTO learners (id, tz) VALUES ($1, $2)
			ON CONFLICT (id) DO UPDATE SET tz = EXCLUDED.tz, updated_at = now()`, id, loc.String()); err != nil {
			return err
		}
		if _, err := tx.Exec(cx, `SELECT 1 FROM learners WHERE id = $1 FOR UPDATE`, id); err != nil {
			return err
		}
		before, err := loadAcademy(cx, tx, id)
		if err != nil {
			return err
		}
		firstToday := !before.active[today]

		// Streak freezes cover missed days, used when the learner comes back.
		if firstToday {
			var last Day
			for d := range before.active {
				if d < today && d > last {
					last = d
				}
			}
			if need := FreezesNeeded(last, today, before.freezes, before.frozen); len(need) > 0 {
				for _, d := range need {
					if _, err := tx.Exec(cx, `INSERT INTO streak_freezes_used VALUES ($1, $2) ON CONFLICT DO NOTHING`, id, dayT(d)); err != nil {
						return err
					}
				}
				if _, err := tx.Exec(cx, `UPDATE learners SET streak_freezes = streak_freezes - $2 WHERE id = $1`, id, len(need)); err != nil {
					return err
				}
				out.Earned.FreezesUsed = len(need)
			}
		}

		if err := fn(cx, tx, before, today); err != nil {
			return err
		}

		after, err := loadAcademy(cx, tx, id)
		if err != nil {
			return err
		}
		award := func(amount int, reason, ref string) (bool, error) {
			tag, err := tx.Exec(cx, `INSERT INTO xp_events (learner_id, amount, reason, ref, day) VALUES ($1, $2, $3, $4, $5)
				ON CONFLICT DO NOTHING`, id, amount, reason, ref, dayT(today))
			return tag.RowsAffected() == 1, err
		}
		for _, m := range Missions(today, after.today(today)) {
			if !m.Done {
				continue
			}
			isNew, err := award(XPMission, "mission", missionRef(today, m.ID))
			if err != nil {
				return err
			}
			if isNew {
				out.Earned.Missions = append(out.Earned.Missions, m)
			}
		}
		if after.weekLearnXP(today) >= after.goal*5 {
			if out.Earned.WeeklyGoal, err = award(XPWeekly, "weekly", weeklyRef(today)); err != nil {
				return err
			}
		}

		after, err = loadAcademy(cx, tx, id) // now with mission and weekly XP
		if err != nil {
			return err
		}
		st := after.stats(c, today)
		for _, d := range c.badges() {
			if _, has := after.badges[d.ID]; has || !d.earned(st) {
				continue
			}
			if _, err := tx.Exec(cx, `INSERT INTO learner_badges VALUES ($1, $2, $3) ON CONFLICT DO NOTHING`, id, d.ID, now); err != nil {
				return err
			}
			b := d.Badge
			b.EarnedAt = &now
			after.badges[d.ID] = now
			out.Earned.Badges = append(out.Earned.Badges, b)
		}
		// A free streak freeze for every 7 days of streak, up to two.
		if firstToday && after.active[today] && st.Streak > 0 && st.Streak%7 == 0 && after.freezes < maxFreezes {
			if _, err := tx.Exec(cx, `UPDATE learners SET streak_freezes = streak_freezes + 1 WHERE id = $1`, id); err != nil {
				return err
			}
			after.freezes++
			out.Earned.FreezeEarned = true
		}
		out.Earned.XP = after.totalXP - before.totalXP
		out.Earned.LevelUp = LevelFor(after.totalXP) > LevelFor(before.totalXP)
		out.Earned.Streak = st.Streak
		out.Summary = buildSummary(after, c, today)
		return nil
	})
	if err != nil {
		return nil, err
	}
	return &out, nil
}

// CompleteLesson records a finished path node and its XP.
func (s *PGStore) CompleteLesson(c *Course, id, lessonID string, correct, total int, loc *time.Location) (*activityResult, error) {
	l := c.lessons[lessonID]
	if l == nil || !l.Ready {
		return nil, ErrNotFound
	}
	return s.activity(c, id, loc, func(cx context.Context, tx pgx.Tx, r *academyRaw, today Day) error {
		if !c.Unlocked(lessonID, r.done) {
			return ErrLocked
		}
		if r.done[lessonID] { // practising a finished lesson wins a heart back
			n, clock, _ := HeartsNow(r.hearts, r.heartsAt, time.Now())
			if n < MaxHearts {
				if _, err := tx.Exec(cx, `UPDATE learners SET hearts = $2, hearts_at = $3 WHERE id = $1`, id, n+1, clock); err != nil {
					return err
				}
			}
		}
		score := 100
		if total > 0 {
			score = correct * 100 / total
		}
		if _, err := tx.Exec(cx, `INSERT INTO lesson_completions (learner_id, lesson_id, first_at, last_at, best_score)
			VALUES ($1, $2, now(), now(), $3)
			ON CONFLICT (learner_id, lesson_id) DO UPDATE SET last_at = now(), times = lesson_completions.times + 1,
				best_score = greatest(lesson_completions.best_score, EXCLUDED.best_score)`, id, lessonID, score); err != nil {
			return err
		}
		ins := `INSERT INTO xp_events (learner_id, amount, reason, ref, day) VALUES ($1, $2, $3, $4, $5) ON CONFLICT DO NOTHING`
		if l.Kind == "challenge" {
			if _, err := tx.Exec(cx, ins, id, XPChallenge, "challenge", "path:"+lessonID, dayT(today)); err != nil {
				return err
			}
		} else if _, err := tx.Exec(cx, ins, id, l.XP, "lesson", lessonID, dayT(today)); err != nil {
			return err
		}
		if correct > 0 {
			if _, err := tx.Exec(cx, ins, id, correct*XPExercise, "exercise", lessonID, dayT(today)); err != nil {
				return err
			}
		}
		return nil
	})
}

// AwardCodeChallenge gives XP for the first solve of a coding challenge.
func (s *PGStore) AwardCodeChallenge(c *Course, id, challengeID string, loc *time.Location) (*activityResult, error) {
	return s.activity(c, id, loc, func(cx context.Context, tx pgx.Tx, _ *academyRaw, today Day) error {
		_, err := tx.Exec(cx, `INSERT INTO xp_events (learner_id, amount, reason, ref, day) VALUES ($1, $2, 'challenge', $3, $4)
			ON CONFLICT DO NOTHING`, id, XPChallenge, "code:"+challengeID, dayT(today))
		return err
	})
}

// LearnerTZ is the time zone the learner last used, for events without one.
func (s *PGStore) LearnerTZ(id string) *time.Location {
	cx, cancel := ctx()
	defer cancel()
	var tz string
	if err := s.pool.QueryRow(cx, `SELECT tz FROM learners WHERE id = $1`, id).Scan(&tz); err == nil {
		if loc, err := time.LoadLocation(tz); err == nil {
			return loc
		}
	}
	return time.UTC
}

// ---------- Leaderboard ----------

type xpRow struct {
	Position int    `json:"position"`
	Nickname string `json:"nickname"`
	WeekXP   int    `json:"weekXP"`
	Level    int    `json:"level"`
	Me       bool   `json:"me"`
}

// WeeklyLeaderboard ranks learners by XP earned since this Monday.
func (s *PGStore) WeeklyLeaderboard(me string, loc *time.Location) ([]xpRow, *xpRow, error) {
	cx, cancel := ctx()
	defer cancel()
	start := weekStart(dayOf(time.Now(), loc))
	rows, err := s.pool.Query(cx, `SELECT l.id, l.nickname,
			coalesce(sum(e.amount) FILTER (WHERE e.day >= $1), 0) AS week, sum(e.amount) AS total
		FROM learners l JOIN xp_events e ON e.learner_id = l.id
		GROUP BY l.id HAVING coalesce(sum(e.amount) FILTER (WHERE e.day >= $1), 0) > 0
		ORDER BY week DESC, max(e.at) ASC`, dayT(start))
	if err != nil {
		return nil, nil, err
	}
	var top []xpRow
	var mine *xpRow
	var id, nick string
	var week, total, pos int
	_, err = pgx.ForEachRow(rows, []any{&id, &nick, &week, &total}, func() error {
		pos++
		r := xpRow{Position: pos, Nickname: displayName(Learner{Nickname: nick}), WeekXP: week, Level: LevelFor(total), Me: id == me}
		if pos <= 20 {
			top = append(top, r)
		}
		if r.Me {
			mine = &r
		}
		return nil
	})
	if top == nil {
		top = []xpRow{}
	}
	return top, mine, err
}

// ---------- Lesson screens and hearts ----------

// LessonScreen returns a lesson for a learner, or ErrNotFound / ErrLocked.
func (s *PGStore) LessonScreen(c *Course, id, lessonID string) (*LessonScreen, error) {
	screen, ok := c.Screen(lessonID)
	if !ok {
		return nil, ErrNotFound
	}
	cx, cancel := ctx()
	defer cancel()
	r, err := loadAcademy(cx, s.pool, id)
	if err != nil {
		return nil, err
	}
	if !c.Unlocked(lessonID, r.done) {
		return nil, ErrLocked
	}
	screen.Review = r.done[lessonID]
	_, _, screen.Hearts = HeartsNow(r.hearts, r.heartsAt, time.Now())
	return screen, nil
}

// LoseHeart takes one heart for a wrong answer in a lesson not yet finished.
// Practising a finished lesson costs nothing.
func (s *PGStore) LoseHeart(c *Course, id, lessonID string) (Hearts, error) {
	if c.lessons[lessonID] == nil {
		return Hearts{}, ErrNotFound
	}
	cx, cancel := ctx()
	defer cancel()
	var out Hearts
	err := pgx.BeginFunc(cx, s.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(cx, `INSERT INTO learners (id) VALUES ($1) ON CONFLICT (id) DO NOTHING`, id); err != nil {
			return err
		}
		var stored int
		var at time.Time
		if err := tx.QueryRow(cx, `SELECT hearts, hearts_at FROM learners WHERE id = $1 FOR UPDATE`, id).Scan(&stored, &at); err != nil {
			return err
		}
		var done bool
		if err := tx.QueryRow(cx, `SELECT EXISTS (SELECT 1 FROM lesson_completions WHERE learner_id = $1 AND lesson_id = $2)`, id, lessonID).Scan(&done); err != nil {
			return err
		}
		now := time.Now()
		n, clock, view := HeartsNow(stored, at, now)
		if done {
			out = view
			return nil
		}
		if n == 0 {
			out = view
			return ErrNoHearts
		}
		if n == MaxHearts {
			clock = now // the refill clock starts with the first lost heart
		}
		if _, err := tx.Exec(cx, `UPDATE learners SET hearts = $2, hearts_at = $3 WHERE id = $1`, id, n-1, clock); err != nil {
			return err
		}
		_, _, out = HeartsNow(n-1, clock, now)
		return nil
	})
	return out, err
}
