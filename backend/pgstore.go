package main

import (
	"context"
	_ "embed"
	"errors"
	"fmt"
	"time"

	"github.com/jackc/pgx/v5"
	"github.com/jackc/pgx/v5/pgxpool"
)

//go:embed db/schema.sql
var schemaSQL string

const queryTimeout = 5 * time.Second

// PGStore keeps everything in PostgreSQL. The tables are created on start.
type PGStore struct {
	pool *pgxpool.Pool
}

func OpenPG(url string) (*PGStore, error) {
	ctx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
	defer cancel()
	pool, err := pgxpool.New(ctx, url)
	if err != nil {
		return nil, fmt.Errorf("postgres config: %w", err)
	}
	if err := pool.Ping(ctx); err != nil {
		pool.Close()
		return nil, fmt.Errorf("connect to postgres: %w", err)
	}
	if _, err := pool.Exec(ctx, schemaSQL); err != nil {
		pool.Close()
		return nil, fmt.Errorf("create tables: %w", err)
	}
	return &PGStore{pool: pool}, nil
}

func (s *PGStore) Close() { s.pool.Close() }

func ctx() (context.Context, context.CancelFunc) {
	return context.WithTimeout(context.Background(), queryTimeout)
}

// querier is a pool or a transaction.
type querier interface {
	Query(context.Context, string, ...any) (pgx.Rows, error)
	QueryRow(context.Context, string, ...any) pgx.Row
}

// load reads one learner; found is false if they have never saved.
func load(c context.Context, q querier, id string, lock bool) (l *Learner, found bool, err error) {
	l = newLearner()
	sql := `SELECT track, hours_per_week, nickname, daily_goal, updated_at FROM learners WHERE id = $1`
	if lock {
		sql += ` FOR UPDATE`
	}
	err = q.QueryRow(c, sql, id).Scan(&l.Track, &l.HoursPerWeek, &l.Nickname, &l.DailyGoal, &l.UpdatedAt)
	if errors.Is(err, pgx.ErrNoRows) {
		return l, false, nil
	}
	if err != nil {
		return nil, false, err
	}
	rows, err := q.Query(c, `SELECT key FROM done WHERE learner_id = $1`, id)
	if err != nil {
		return nil, false, err
	}
	keys, err := pgx.CollectRows(rows, pgx.RowTo[string])
	if err != nil {
		return nil, false, err
	}
	for _, k := range keys {
		l.Done[k] = true
	}
	rows, err = q.Query(c, `SELECT challenge_id, solved_at FROM solves WHERE learner_id = $1`, id)
	if err != nil {
		return nil, false, err
	}
	var cid string
	var at time.Time
	_, err = pgx.ForEachRow(rows, []any{&cid, &at}, func() error { l.Solved[cid] = at.UTC(); return nil })
	return l, true, err
}

func (s *PGStore) Get(id string) (Learner, error) {
	c, cancel := ctx()
	defer cancel()
	l, _, err := load(c, s.pool, id, false)
	if err != nil {
		return Learner{}, err
	}
	return *l, nil
}

func (s *PGStore) All() (map[string]Learner, error) {
	c, cancel := ctx()
	defer cancel()
	out := map[string]Learner{}
	rows, err := s.pool.Query(c, `SELECT id, track, hours_per_week, nickname, daily_goal, updated_at FROM learners`)
	if err != nil {
		return nil, err
	}
	var id string
	l := newLearner()
	if _, err := pgx.ForEachRow(rows, []any{&id, &l.Track, &l.HoursPerWeek, &l.Nickname, &l.DailyGoal, &l.UpdatedAt}, func() error {
		c := *newLearner()
		c.Track, c.HoursPerWeek, c.Nickname, c.DailyGoal, c.UpdatedAt = l.Track, l.HoursPerWeek, l.Nickname, l.DailyGoal, l.UpdatedAt
		out[id] = c
		return nil
	}); err != nil {
		return nil, err
	}
	var key string
	rows, err = s.pool.Query(c, `SELECT learner_id, key FROM done`)
	if err != nil {
		return nil, err
	}
	if _, err := pgx.ForEachRow(rows, []any{&id, &key}, func() error { out[id].Done[key] = true; return nil }); err != nil {
		return nil, err
	}
	var at time.Time
	rows, err = s.pool.Query(c, `SELECT learner_id, challenge_id, solved_at FROM solves`)
	if err != nil {
		return nil, err
	}
	_, err = pgx.ForEachRow(rows, []any{&id, &key, &at}, func() error { out[id].Solved[key] = at.UTC(); return nil })
	return out, err
}

// Update locks the learner's row, applies fn, and writes back what changed.
func (s *PGStore) Update(id string, fn func(*Learner)) (Learner, error) {
	c, cancel := ctx()
	defer cancel()
	var out Learner
	err := pgx.BeginFunc(c, s.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(c, `INSERT INTO learners (id) VALUES ($1) ON CONFLICT DO NOTHING`, id); err != nil {
			return err
		}
		l, _, err := load(c, tx, id, true)
		if err != nil {
			return err
		}
		before := copyLearner(l)
		fn(l)
		l.UpdatedAt = time.Now().UTC()
		if _, err := tx.Exec(c, `UPDATE learners SET track = $2, hours_per_week = $3, nickname = $4, daily_goal = $5, updated_at = $6 WHERE id = $1`,
			id, l.Track, l.HoursPerWeek, l.Nickname, l.DailyGoal, l.UpdatedAt); err != nil {
			return err
		}
		var add, remove []string
		for k, v := range l.Done {
			if v && !before.Done[k] {
				add = append(add, k)
			}
		}
		for k := range before.Done {
			if !l.Done[k] {
				remove = append(remove, k)
			}
		}
		if len(remove) > 0 {
			if _, err := tx.Exec(c, `DELETE FROM done WHERE learner_id = $1 AND key = ANY($2)`, id, remove); err != nil {
				return err
			}
		}
		if len(add) > 0 {
			if _, err := tx.Exec(c, `INSERT INTO done (learner_id, key) SELECT $1, unnest($2::text[]) ON CONFLICT DO NOTHING`, id, add); err != nil {
				return err
			}
		}
		for k, v := range l.Done {
			if !v {
				delete(l.Done, k)
			}
		}
		out = *l
		return nil
	})
	return out, err
}

// Solve records the first solve time and keeps the learner's latest passing code.
func (s *PGStore) Solve(learnerID, challengeID, code string) (Learner, error) {
	c, cancel := ctx()
	defer cancel()
	now := time.Now().UTC()
	var out Learner
	err := pgx.BeginFunc(c, s.pool, func(tx pgx.Tx) error {
		if _, err := tx.Exec(c, `INSERT INTO learners (id, updated_at) VALUES ($1, $2)
			ON CONFLICT (id) DO UPDATE SET updated_at = EXCLUDED.updated_at`, learnerID, now); err != nil {
			return err
		}
		if _, err := tx.Exec(c, `INSERT INTO solves (learner_id, challenge_id, solved_at) VALUES ($1, $2, $3)
			ON CONFLICT DO NOTHING`, learnerID, challengeID, now); err != nil {
			return err
		}
		if _, err := tx.Exec(c, `INSERT INTO solutions (id, challenge_id, learner_id, code, at) VALUES ($1, $2, $3, $4, $5)
			ON CONFLICT (challenge_id, learner_id) DO UPDATE
			SET code = EXCLUDED.code, at = EXCLUDED.at WHERE solutions.code <> EXCLUDED.code`,
			newID(), challengeID, learnerID, code, now); err != nil {
			return err
		}
		l, _, err := load(c, tx, learnerID, false)
		if err != nil {
			return err
		}
		out = *l
		return nil
	})
	return out, err
}

func (s *PGStore) Solutions(challengeID string) ([]Solution, error) {
	c, cancel := ctx()
	defer cancel()
	rows, err := s.pool.Query(c, `SELECT s.id, s.learner_id, s.code, s.at, COALESCE(array_agg(v.voter_id) FILTER (WHERE v.voter_id IS NOT NULL), '{}')
		FROM solutions s LEFT JOIN votes v ON v.solution_id = s.id
		WHERE s.challenge_id = $1 GROUP BY s.id`, challengeID)
	if err != nil {
		return nil, err
	}
	var out []Solution
	var sol Solution
	var voters []string
	_, err = pgx.ForEachRow(rows, []any{&sol.ID, &sol.Learner, &sol.Code, &sol.At, &voters}, func() error {
		v := map[string]bool{}
		for _, id := range voters {
			v[id] = true
		}
		out = append(out, Solution{ID: sol.ID, Challenge: challengeID, Learner: sol.Learner, Code: sol.Code, At: sol.At.UTC(), Votes: v})
		return nil
	})
	return out, err
}

func (s *PGStore) Vote(challengeID, solutionID, voterID string, up bool) error {
	c, cancel := ctx()
	defer cancel()
	var author string
	err := s.pool.QueryRow(c, `SELECT learner_id FROM solutions WHERE id = $1 AND challenge_id = $2`, solutionID, challengeID).Scan(&author)
	if errors.Is(err, pgx.ErrNoRows) {
		return ErrNotFound
	}
	if err != nil {
		return err
	}
	if author == voterID {
		return ErrOwnVote
	}
	if up {
		_, err = s.pool.Exec(c, `INSERT INTO votes (solution_id, voter_id) VALUES ($1, $2) ON CONFLICT DO NOTHING`, solutionID, voterID)
	} else {
		_, err = s.pool.Exec(c, `DELETE FROM votes WHERE solution_id = $1 AND voter_id = $2`, solutionID, voterID)
	}
	return err
}

func (s *PGStore) SolvedCounts() (map[string]int, error) {
	return s.counts(`SELECT challenge_id, count(*) FROM solves GROUP BY challenge_id`)
}

func (s *PGStore) Stats() (int, map[string]int, error) {
	c, cancel := ctx()
	defer cancel()
	var n int
	if err := s.pool.QueryRow(c, `SELECT count(*) FROM learners`).Scan(&n); err != nil {
		return 0, nil, err
	}
	counts, err := s.counts(`SELECT key, count(*) FROM done GROUP BY key`)
	return n, counts, err
}

func (s *PGStore) counts(sql string) (map[string]int, error) {
	c, cancel := ctx()
	defer cancel()
	rows, err := s.pool.Query(c, sql)
	if err != nil {
		return nil, err
	}
	out := map[string]int{}
	var k string
	var n int
	_, err = pgx.ForEachRow(rows, []any{&k, &n}, func() error { out[k] = n; return nil })
	return out, err
}

// ImportFiles copies a FileStore's data into PostgreSQL. Rows that already
// exist are left alone, so running it twice is safe.
func (s *PGStore) ImportFiles(fs *FileStore) (learners, solutions int, err error) {
	c, cancel := context.WithTimeout(context.Background(), time.Minute)
	defer cancel()
	all, _ := fs.All()
	err = pgx.BeginFunc(c, s.pool, func(tx pgx.Tx) error {
		for id, l := range all {
			tag, err := tx.Exec(c, `INSERT INTO learners (id, track, hours_per_week, nickname, updated_at) VALUES ($1, $2, $3, $4, $5)
				ON CONFLICT DO NOTHING`, id, l.Track, l.HoursPerWeek, l.Nickname, l.UpdatedAt)
			if err != nil {
				return err
			}
			learners += int(tag.RowsAffected())
			for k, v := range l.Done {
				if v {
					if _, err := tx.Exec(c, `INSERT INTO done VALUES ($1, $2) ON CONFLICT DO NOTHING`, id, k); err != nil {
						return err
					}
				}
			}
			for cid, at := range l.Solved {
				if _, err := tx.Exec(c, `INSERT INTO solves VALUES ($1, $2, $3) ON CONFLICT DO NOTHING`, id, cid, at); err != nil {
					return err
				}
			}
		}
		fs.mu.RLock()
		defer fs.mu.RUnlock()
		for _, sol := range fs.solutions {
			tag, err := tx.Exec(c, `INSERT INTO solutions (id, challenge_id, learner_id, code, at) VALUES ($1, $2, $3, $4, $5)
				ON CONFLICT DO NOTHING`, sol.ID, sol.Challenge, sol.Learner, sol.Code, sol.At)
			if err != nil {
				return err
			}
			solutions += int(tag.RowsAffected())
			for voter := range sol.Votes {
				if _, err := tx.Exec(c, `INSERT INTO votes VALUES ($1, $2) ON CONFLICT DO NOTHING`, sol.ID, voter); err != nil {
					return err
				}
			}
		}
		return nil
	})
	return learners, solutions, err
}
