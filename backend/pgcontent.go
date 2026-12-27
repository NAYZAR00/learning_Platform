package main

import (
	"context"
	"fmt"
	"time"

	"github.com/jackc/pgx/v5"
)

// HasContent reports whether the lesson tables have been filled.
func (s *PGStore) HasContent() (bool, error) {
	c, cancel := ctx()
	defer cancel()
	var n int
	err := s.pool.QueryRow(c, `SELECT count(*) FROM stages`).Scan(&n)
	return n > 0, err
}

// SeedContent replaces all lesson content in the database with r and chs,
// in one transaction. Learner progress is not touched.
func (s *PGStore) SeedContent(r *Roadmap, chs []Challenge) error {
	c, cancel := context.WithTimeout(context.Background(), time.Minute)
	defer cancel()
	return pgx.BeginFunc(c, s.pool, func(tx pgx.Tx) error {
		// Stages cascade to topics, lessons and challenges.
		if _, err := tx.Exec(c, `DELETE FROM stages; DELETE FROM tracks`); err != nil {
			return err
		}
		b := &pgx.Batch{}
		for i, t := range r.Tracks {
			b.Queue(`INSERT INTO tracks (id, position, name) VALUES ($1, $2, $3)`, t.ID, i, t.Name)
		}
		for i, st := range r.Stages {
			b.Queue(`INSERT INTO stages (id, position, name, short, hours, core, why, project, resources)
				VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9)`,
				st.ID, i, st.Name, st.Short, st.Hours, st.Core, st.Why, st.Project, st.Resources)
			for j, t := range st.Topics {
				b.Queue(`INSERT INTO topics (stage_id, position, title, detail, body, example, note, quiz, sections, points, mistakes)
					VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11)`,
					st.ID, j, t.Title, t.Detail, t.Body, t.Example, t.Note, t.Quiz, t.Sections, t.Points, t.Mistakes)
			}
			l := st.Lesson
			b.Queue(`INSERT INTO lessons (stage_id, title, minutes, setup, goal, steps, code, explain, expected,
					troubleshoot, next, runnable, packages, run_note)
				VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12, $13, $14)`,
				st.ID, l.Title, l.Minutes, l.Setup, l.Goal, l.Steps, l.Code, l.Explain, l.Expected,
				l.Troubleshoot, l.Next, l.Runnable, nonNil(l.Packages), l.RunNote)
		}
		for i, ch := range chs {
			b.Queue(`INSERT INTO challenges (id, stage_id, position, title, level, description, starter, tests)
				VALUES ($1, $2, $3, $4, $5, $6, $7, $8)`,
				ch.ID, ch.Stage, i, ch.Title, ch.Level, ch.Description, ch.Starter, ch.Tests)
		}
		return tx.SendBatch(c, b).Close()
	})
}

// LoadContent reads the roadmap and challenges from the database.
func (s *PGStore) LoadContent() (*Roadmap, []Challenge, error) {
	c, cancel := context.WithTimeout(context.Background(), 30*time.Second)
	defer cancel()
	r := &Roadmap{}

	rows, err := s.pool.Query(c, `SELECT id, name FROM tracks ORDER BY position`)
	if err != nil {
		return nil, nil, err
	}
	if r.Tracks, err = pgx.CollectRows(rows, pgx.RowToStructByPos[Track]); err != nil {
		return nil, nil, fmt.Errorf("tracks: %w", err)
	}

	rows, err = s.pool.Query(c, `SELECT id, name, short, hours, core, why, project, resources FROM stages ORDER BY position`)
	if err != nil {
		return nil, nil, err
	}
	var st Stage
	if _, err := pgx.ForEachRow(rows, []any{&st.ID, &st.Name, &st.Short, &st.Hours, &st.Core, &st.Why, &st.Project, &st.Resources}, func() error {
		r.Stages = append(r.Stages, st)
		st = Stage{}
		return nil
	}); err != nil {
		return nil, nil, fmt.Errorf("stages: %w", err)
	}
	byID := map[string]*Stage{}
	for i := range r.Stages {
		byID[r.Stages[i].ID] = &r.Stages[i]
	}

	rows, err = s.pool.Query(c, `SELECT stage_id, title, detail, body, example, note, quiz, sections, points, mistakes
		FROM topics ORDER BY stage_id, position`)
	if err != nil {
		return nil, nil, err
	}
	var sid string
	var t Topic
	if _, err := pgx.ForEachRow(rows, []any{&sid, &t.Title, &t.Detail, &t.Body, &t.Example, &t.Note, &t.Quiz, &t.Sections, &t.Points, &t.Mistakes}, func() error {
		if s := byID[sid]; s != nil {
			s.Topics = append(s.Topics, t)
		}
		t = Topic{}
		return nil
	}); err != nil {
		return nil, nil, fmt.Errorf("topics: %w", err)
	}

	rows, err = s.pool.Query(c, `SELECT stage_id, title, minutes, setup, goal, steps, code, explain, expected,
		troubleshoot, next, runnable, packages, run_note FROM lessons`)
	if err != nil {
		return nil, nil, err
	}
	var l Lesson
	if _, err := pgx.ForEachRow(rows, []any{&sid, &l.Title, &l.Minutes, &l.Setup, &l.Goal, &l.Steps, &l.Code, &l.Explain,
		&l.Expected, &l.Troubleshoot, &l.Next, &l.Runnable, &l.Packages, &l.RunNote}, func() error {
		if len(l.Packages) == 0 {
			l.Packages = nil
		}
		if s := byID[sid]; s != nil {
			s.Lesson = l
		}
		l = Lesson{}
		return nil
	}); err != nil {
		return nil, nil, fmt.Errorf("lessons: %w", err)
	}

	rows, err = s.pool.Query(c, `SELECT id, stage_id, title, level, description, starter, tests FROM challenges ORDER BY position`)
	if err != nil {
		return nil, nil, err
	}
	var chs []Challenge
	var ch Challenge
	if _, err := pgx.ForEachRow(rows, []any{&ch.ID, &ch.Stage, &ch.Title, &ch.Level, &ch.Description, &ch.Starter, &ch.Tests}, func() error {
		chs = append(chs, ch)
		ch = Challenge{}
		return nil
	}); err != nil {
		return nil, nil, fmt.Errorf("challenges: %w", err)
	}

	if len(r.Stages) == 0 {
		return nil, nil, fmt.Errorf("the database has no lesson content; run with -seed-content")
	}
	r.index()
	return r, chs, nil
}

func nonNil(s []string) []string {
	if s == nil {
		return []string{}
	}
	return s
}
