-- Tables for the AI roadmap. Run automatically when the server starts.
CREATE TABLE IF NOT EXISTS learners (
    id             text PRIMARY KEY,
    track          text NOT NULL DEFAULT 'app',
    hours_per_week integer NOT NULL DEFAULT 8,
    nickname       text NOT NULL DEFAULT '',
    updated_at     timestamptz NOT NULL DEFAULT now()
);

-- Ticked topics and lessons, e.g. key 'math-2' or 'ml-L'.
CREATE TABLE IF NOT EXISTS done (
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    key        text NOT NULL,
    PRIMARY KEY (learner_id, key)
);

-- First time each learner solved each challenge.
CREATE TABLE IF NOT EXISTS solves (
    learner_id   text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    challenge_id text NOT NULL,
    solved_at    timestamptz NOT NULL,
    PRIMARY KEY (learner_id, challenge_id)
);
CREATE INDEX IF NOT EXISTS solves_challenge ON solves (challenge_id);

-- Each learner's latest passing code for a challenge.
CREATE TABLE IF NOT EXISTS solutions (
    id           text PRIMARY KEY,
    challenge_id text NOT NULL,
    learner_id   text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    code         text NOT NULL,
    at           timestamptz NOT NULL,
    UNIQUE (challenge_id, learner_id)
);

CREATE TABLE IF NOT EXISTS votes (
    solution_id text NOT NULL REFERENCES solutions (id) ON DELETE CASCADE,
    voter_id    text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    PRIMARY KEY (solution_id, voter_id)
);

-- ---------- Lesson content ----------
-- Filled from data/roadmap.json and data/challenges.json the first time the
-- server starts, or again with `go run . -seed-content`.
CREATE TABLE IF NOT EXISTS tracks (
    id       text PRIMARY KEY,
    position integer NOT NULL,
    name     text NOT NULL
);

CREATE TABLE IF NOT EXISTS stages (
    id        text PRIMARY KEY,
    position  integer NOT NULL,
    name      text NOT NULL,
    short     text NOT NULL,
    hours     integer NOT NULL,
    core      text[] NOT NULL,   -- track ids this stage is core for
    why       text NOT NULL,
    project   text NOT NULL,
    resources jsonb NOT NULL     -- [{title, url, note}]
);

-- One row per tutorial page.
CREATE TABLE IF NOT EXISTS topics (
    stage_id text NOT NULL REFERENCES stages (id) ON DELETE CASCADE,
    position integer NOT NULL,
    title    text NOT NULL,
    detail   text NOT NULL,
    body     text[] NOT NULL,
    example  jsonb NOT NULL,     -- {lang, runnable, code}
    note     text NOT NULL DEFAULT '',
    quiz     jsonb NOT NULL,     -- {question, options, answer, why}
    sections jsonb NOT NULL,     -- [{heading, body}]
    points   text[] NOT NULL,
    mistakes text[] NOT NULL,
    PRIMARY KEY (stage_id, position)
);

-- One practical lesson per stage.
CREATE TABLE IF NOT EXISTS lessons (
    stage_id     text PRIMARY KEY REFERENCES stages (id) ON DELETE CASCADE,
    title        text NOT NULL,
    minutes      integer NOT NULL,
    setup        text NOT NULL,
    goal         text NOT NULL,
    steps        text[] NOT NULL,
    code         text NOT NULL,
    explain      text[] NOT NULL,
    expected     text NOT NULL,
    troubleshoot text[] NOT NULL,
    next         text[] NOT NULL,
    runnable     boolean NOT NULL,
    packages     text[] NOT NULL DEFAULT '{}',
    run_note     text NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS challenges (
    id          text PRIMARY KEY,
    stage_id    text NOT NULL REFERENCES stages (id) ON DELETE CASCADE,
    position    integer NOT NULL,
    title       text NOT NULL,
    level       integer NOT NULL CHECK (level BETWEEN 1 AND 4),
    description text[] NOT NULL,
    starter     text NOT NULL,
    tests       text NOT NULL
);

-- ---------- Python Academy ----------
ALTER TABLE learners ADD COLUMN IF NOT EXISTS daily_goal integer NOT NULL DEFAULT 30;
ALTER TABLE learners ADD COLUMN IF NOT EXISTS streak_freezes integer NOT NULL DEFAULT 1;
ALTER TABLE learners ADD COLUMN IF NOT EXISTS tz text NOT NULL DEFAULT 'UTC';

-- The course: 13 units, each a path of lessons, a challenge and a checkpoint.
CREATE TABLE IF NOT EXISTS academy_units (
    id          text PRIMARY KEY,
    number      integer NOT NULL UNIQUE,
    title       text NOT NULL,
    description text NOT NULL,
    color       text NOT NULL
);

CREATE TABLE IF NOT EXISTS academy_lessons (
    id       text PRIMARY KEY,
    unit_id  text NOT NULL REFERENCES academy_units (id) ON DELETE CASCADE,
    position integer NOT NULL,
    kind     text NOT NULL CHECK (kind IN ('lesson', 'challenge', 'checkpoint')),
    title    text NOT NULL,
    xp       integer NOT NULL
);

CREATE TABLE IF NOT EXISTS lesson_completions (
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    lesson_id  text NOT NULL,
    first_at   timestamptz NOT NULL,
    last_at    timestamptz NOT NULL,
    times      integer NOT NULL DEFAULT 1,
    best_score integer NOT NULL DEFAULT 0, -- percent of exercises right
    PRIMARY KEY (learner_id, lesson_id)
);

-- Every XP award. `day` is the learner's local date when it was earned.
CREATE TABLE IF NOT EXISTS xp_events (
    id         bigserial PRIMARY KEY,
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    amount     integer NOT NULL CHECK (amount > 0),
    reason     text NOT NULL CHECK (reason IN ('lesson', 'exercise', 'challenge', 'mission', 'weekly', 'course', 'chest')),
    ref        text NOT NULL DEFAULT '',
    day        date NOT NULL,
    at         timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS xp_events_learner_day ON xp_events (learner_id, day);
-- Challenges, missions and weekly goals pay out once.
CREATE UNIQUE INDEX IF NOT EXISTS xp_events_once ON xp_events (learner_id, reason, ref)
    WHERE reason IN ('challenge', 'mission', 'weekly');
-- 'course' XP (exams, practical tests, modules) is paid once per ref too.
CREATE UNIQUE INDEX IF NOT EXISTS xp_events_course_once ON xp_events (learner_id, ref) WHERE reason = 'course';
-- A practice mission's treasure chest pays once.
CREATE UNIQUE INDEX IF NOT EXISTS xp_events_chest_once ON xp_events (learner_id, ref) WHERE reason = 'chest';
-- Older databases allow the 'course' and 'chest' reasons too.
ALTER TABLE xp_events DROP CONSTRAINT IF EXISTS xp_events_reason_check;
ALTER TABLE xp_events ADD CONSTRAINT xp_events_reason_check
    CHECK (reason IN ('lesson', 'exercise', 'challenge', 'mission', 'weekly', 'course', 'chest'));

CREATE TABLE IF NOT EXISTS streak_freezes_used (
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    day        date NOT NULL,
    PRIMARY KEY (learner_id, day)
);

CREATE TABLE IF NOT EXISTS learner_badges (
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    badge      text NOT NULL,
    earned_at  timestamptz NOT NULL,
    PRIMARY KEY (learner_id, badge)
);

-- Hearts: lost on wrong answers in new lessons, one comes back every 30 minutes.
ALTER TABLE learners ADD COLUMN IF NOT EXISTS hearts integer NOT NULL DEFAULT 5;
ALTER TABLE learners ADD COLUMN IF NOT EXISTS hearts_at timestamptz NOT NULL DEFAULT now();

-- Lesson screens: objective, explanation, example and exercises, as JSON.
CREATE TABLE IF NOT EXISTS academy_content (
    lesson_id text PRIMARY KEY REFERENCES academy_lessons (id) ON DELETE CASCADE,
    body      jsonb NOT NULL
);

-- AI tutor: messages sent per learner per day, to cap API spending.
CREATE TABLE IF NOT EXISTS tutor_usage (
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    day        date NOT NULL,
    messages   integer NOT NULL DEFAULT 0,
    PRIMARY KEY (learner_id, day)
);

-- The same for all learners together. It has no learner id, so removing a
-- learner doesn't lower the day's count.
CREATE TABLE IF NOT EXISTS tutor_totals (
    day      date PRIMARY KEY,
    messages integer NOT NULL DEFAULT 0
);

-- Coding Practice: the challenge bank (seeded from data/practice.json).
CREATE TABLE IF NOT EXISTS practice_categories (
    id       text PRIMARY KEY,
    position integer NOT NULL,
    title    text NOT NULL
);
CREATE TABLE IF NOT EXISTS practice_challenges (
    id         text PRIMARY KEY,
    position   integer NOT NULL,
    category   text NOT NULL REFERENCES practice_categories (id),
    difficulty text NOT NULL CHECK (difficulty IN ('easy', 'medium', 'hard')),
    kind       text NOT NULL,
    data       jsonb NOT NULL
);

-- Every Run and Submit, with the code and the test results.
CREATE TABLE IF NOT EXISTS practice_submissions (
    id           bigserial PRIMARY KEY,
    learner_id   text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    challenge_id text NOT NULL,
    mode         text NOT NULL CHECK (mode IN ('run', 'submit')),
    code         text NOT NULL,
    ok           boolean NOT NULL,
    passed       integer NOT NULL,
    total        integer NOT NULL,
    ms           real NOT NULL,
    error        text NOT NULL DEFAULT '',
    results      jsonb NOT NULL DEFAULT '[]',
    output       text NOT NULL DEFAULT '',
    day          date NOT NULL,
    at           timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS practice_submissions_learner ON practice_submissions (learner_id, challenge_id, at DESC);

-- One row per learner and challenge they opened.
CREATE TABLE IF NOT EXISTS practice_progress (
    learner_id    text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    challenge_id  text NOT NULL,
    category      text NOT NULL,
    difficulty    text NOT NULL,
    kind          text NOT NULL,
    started_at    timestamptz NOT NULL DEFAULT now(),
    submits       integer NOT NULL DEFAULT 0,
    solved_at     timestamptz,
    solved_day    date,
    solve_seconds integer,
    best_ms       real,
    PRIMARY KEY (learner_id, challenge_id)
);

-- ---------- Python Programming course ----------

-- Course content: the outline, lessons, exams and coding tasks (kind says which).
CREATE TABLE IF NOT EXISTS course_docs (
    id       text PRIMARY KEY,
    kind     text NOT NULL,
    position integer NOT NULL DEFAULT 0,
    data     jsonb NOT NULL
);

-- Best result per learner for each quiz (ref = lesson), exam and practical test (ref = module),
-- and module completion.
CREATE TABLE IF NOT EXISTS course_progress (
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    kind       text NOT NULL CHECK (kind IN ('quiz', 'exam', 'test', 'module')),
    ref        text NOT NULL,
    best       real NOT NULL DEFAULT 0,
    attempts   integer NOT NULL DEFAULT 0,
    passed_at  timestamptz,
    updated_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (learner_id, kind, ref)
);

-- Every quiz and exam attempt, with the graded answers.
CREATE TABLE IF NOT EXISTS course_attempts (
    id         bigserial PRIMARY KEY,
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    kind       text NOT NULL,
    ref        text NOT NULL,
    score      real NOT NULL,
    passed     boolean NOT NULL,
    detail     jsonb NOT NULL DEFAULT '{}',
    at         timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS course_attempts_learner ON course_attempts (learner_id, kind, ref, at DESC);

-- An exam in progress: which questions were drawn and how arrange lines were shuffled.
CREATE TABLE IF NOT EXISTS course_exam_sessions (
    id           text PRIMARY KEY,
    learner_id   text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    module       text NOT NULL,
    questions    jsonb NOT NULL,
    created_at   timestamptz NOT NULL DEFAULT now(),
    submitted_at timestamptz
);

-- ---------- Accounts, notifications and the mini quiz ----------

-- An account puts a username and password on a learner's progress.
CREATE TABLE IF NOT EXISTS accounts (
    learner_id text PRIMARY KEY REFERENCES learners (id) ON DELETE CASCADE,
    username   text NOT NULL UNIQUE, -- lower case
    password   text NOT NULL,        -- pbkdf2-sha256$rounds$salt$hash
    created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS sessions (
    token_hash bytea PRIMARY KEY,    -- SHA-256 of the cookie
    learner_id text NOT NULL REFERENCES accounts (learner_id) ON DELETE CASCADE,
    created_at timestamptz NOT NULL DEFAULT now(),
    expires_at timestamptz NOT NULL
);
CREATE INDEX IF NOT EXISTS sessions_learner ON sessions (learner_id);

-- Older learners start with everything read; for new ones everything is new.
ALTER TABLE learners ADD COLUMN IF NOT EXISTS notifications_seen_at timestamptz NOT NULL DEFAULT now();
ALTER TABLE learners ALTER COLUMN notifications_seen_at SET DEFAULT 'epoch';

-- The daily mini quiz, once per learner and day.
CREATE TABLE IF NOT EXISTS mini_quizzes (
    learner_id text NOT NULL REFERENCES learners (id) ON DELETE CASCADE,
    day        date NOT NULL,
    score      integer NOT NULL,
    total      integer NOT NULL,
    PRIMARY KEY (learner_id, day)
);

-- ---------- Roles and administration (admin.go) ----------

ALTER TABLE accounts ADD COLUMN IF NOT EXISTS role text NOT NULL DEFAULT 'student' CHECK (role IN ('student', 'instructor', 'admin'));
ALTER TABLE accounts ADD COLUMN IF NOT EXISTS suspended_at timestamptz; -- set: this account can't sign in

-- Feedback from an instructor or admin on one submission.
CREATE TABLE IF NOT EXISTS submission_reviews (
    submission_id bigint PRIMARY KEY REFERENCES practice_submissions (id) ON DELETE CASCADE,
    reviewer      text NOT NULL, -- username, kept if the account goes
    verdict       text NOT NULL CHECK (verdict IN ('good', 'changes')),
    feedback      text NOT NULL DEFAULT '',
    at            timestamptz NOT NULL DEFAULT now()
);

-- Messages from the admins, shown under every learner's notifications.
CREATE TABLE IF NOT EXISTS announcements (
    id         bigserial PRIMARY KEY,
    title      text NOT NULL,
    body       text NOT NULL,
    author     text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now(),
    until      timestamptz -- null: until it is removed
);

-- Who changed what. Rows are only ever added.
CREATE TABLE IF NOT EXISTS admin_log (
    id     bigserial PRIMARY KEY,
    actor  text NOT NULL,
    action text NOT NULL,
    target text NOT NULL DEFAULT '',
    detail text NOT NULL DEFAULT '',
    at     timestamptz NOT NULL DEFAULT now()
);

-- ---------- Edited content (content.go) ----------

-- Everything written on the admin pages, on top of the built-in content. The
-- newest row that isn't a draft counts: live (use data), hidden, or original
-- (back to the built-in text). An item has one draft at most.
CREATE TABLE IF NOT EXISTS content_versions (
    id     bigserial PRIMARY KEY,
    kind   text NOT NULL,
    ref    text NOT NULL,
    state  text NOT NULL CHECK (state IN ('draft', 'live', 'hidden', 'original')),
    data   jsonb,
    author text NOT NULL,
    at     timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS content_versions_item ON content_versions (kind, ref, id DESC);

-- Myanmar text for edited content, added to the site's dictionary.
CREATE TABLE IF NOT EXISTS content_translations (
    en     text PRIMARY KEY,
    my     text NOT NULL,
    author text NOT NULL,
    at     timestamptz NOT NULL DEFAULT now()
);
