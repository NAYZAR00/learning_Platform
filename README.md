# Python Academy

A game-like way to learn Python, from your first `print` to generative AI.
The home page (`/`) shows the next step, daily missions and the Learning World; `/path` has the curriculum in
detail: 7 stages, 19 units. Learn, practise, take on challenges, build projects.
The original AI learning roadmap still lives at `/roadmap`, with its
tutorials (`/learn/...`) and coding challenges (`/challenges`).

## Python Academy

Each unit has four lessons, a coding challenge and a checkpoint. Inside a unit, a step opens
when the one before it is done. A unit opens when the units it needs are finished, so
Mathematics and Data Science can be taken in either order. `backend/data/curriculum.json` holds
the stages, their levels, what each needs, and which units, course modules and coding topics
belong to them. The course is in `backend/data/academy.json`
and is copied into PostgreSQL the first time the server starts (or with
`-seed-content`). The academy needs PostgreSQL; without it its endpoints
answer 503.

XP and rules (`backend/academy.go`):

| Earned for | XP |
| --- | --- |
| A lesson or checkpoint | 10–20 (the step's own XP) |
| Each correct exercise answer | 5 |
| A coding challenge, first time | 20 (path challenges and the `/challenges` problems) |
| Each daily mission | 30 |
| The weekly goal (5 × daily goal) | 50 |

- **Levels**: level *n* starts at 25·n·(n−1) XP (50, 150, 300, 500 …).
- **Streaks** count days with lesson, exercise or challenge XP, in the
  learner's own time zone. Coming back after a gap uses streak freezes,
  one per missed day, if there are enough. Every 7th streak day earns a
  freeze, up to 2.
- **Missions**: "earn your daily goal" plus two that change every day.
- **Badges**: 12, from "First steps" to "AI ready".

### Lessons

Every lesson is a **mission** that fills the window (`frontend/src/mission/`),
for the learning path (`/lesson/{id}`) and for the Python course
(`/course/lesson/{id}`):

- **Left**: the missions around this one, finished, open or locked, with progress.
- **Middle**: the briefing (objectives that tick themselves off, and rewards),
  then the explanation, or the question that is open.
- **Right**: the editor with Run, Stop, typed input, hints and errors explained
  in plain words. **Step by step** replays the program line by line and shows
  every value it makes (the first 400 steps).
- **Bottom**: Learn, Practice and Quiz, the previous and next mission, and
  Complete mission, which goes to whatever is still missing.

Smaller screens put the editor under the lesson and the list in a drawer. On the
learning path, Practice holds the hands-on questions (gaps, ordering, writing)
and Quiz the others; the last right answer finishes the mission. A wrong answer
shows the right one with an explanation, costs a heart, and comes back at the
end. Out of hearts closes Practice and Quiz, not the lesson. A place in a
mission is kept in the browser, so leaving loses nothing. The rewards screen
shows XP, answers right first time, time, daily missions, new badges and level-ups.

- `MissionFrame.tsx` lays out the panels; `Curriculum.tsx`, `Briefing.tsx`,
  `QuestionPanel.tsx` and `Workbench.tsx` fill them.
- `UnitMission.tsx` and `CourseMission.tsx` are the two kinds of lesson.
- `useRound.ts` asks a set of questions until all are right; `useHearts.ts` counts hearts.
- `trace.ts` records a run with Python's own tracing, in the browser; `StepView.tsx` replays it.

Seven exercise types (fields in `backend/lessons.go`):

| Type | The learner… |
| --- | --- |
| `choice` | picks an answer |
| `output` | predicts what code prints |
| `blanks` | fills `___` gaps from a word bank |
| `arrange` | puts lines of code in order (another order that prints the same thing also counts) |
| `error` | taps the line with the mistake |
| `match` | pairs terms with meanings |
| `write` | writes code that must pass tests, run in the browser |

`write` tests use `check(...)` as in the coding challenges, plus `_OUTPUT`
(what the code printed), `_CODE` (its source), `run_with(name=value)` (run it
again with another starting value, returns the output) and `rerun(...)`
(same, returns the variables). Model solutions stay on the server.

**Hearts**: 5. A wrong answer in a new lesson costs one; at 0 the lesson
stops. One heart refills every 30 minutes. Practising a lesson you've already
finished costs no hearts and wins one back.

**Checkpoints** have no content of their own: they take two questions from
each lesson of their unit.

**Projects** (`/projects`): six real-world projects, from a folder tidier to the capstone. They
are written in `content/projects.py`, checked with `python3 -I content/verify_projects.py .`
(needs the sandbox image) and saved in `backend/data/projects.json`, which is built into the
server. Submitted code is tested in the sandbox; projects that pass make up the portfolio.

**Playground** (`/playground`) runs any Python in the browser. Nothing is graded or sent anywhere.

**Statistics**: `backend/insights.go` works out skills, quiz results, weak topics, history and the
recommended next step from the progress that was already saved.

**Content**: all 19 units are written (`backend/data/lessons/u1.json`…), in
`content/lessons_u1_3.py`, `lessons_u4_6.py`, `lessons_u7_9.py`,
`lessons_u10_13.py`, `lessons_u14_16.py` and `lessons_u17_19.py`. IDs show the order they were
written in, not the order on the path (u14 is Unit 9). Units on data and models use NumPy, pandas and scikit-learn, which the
browser loads by itself; the checker skips them when the local Python lacks
those libraries, so check them in the browser's Python too (`--check-only`).
Then `python3 -I content/verify_lessons.py .` runs every
answer, example and model solution, then writes the JSON. After changing
lessons, restart the server once with `-seed-content`.

### Home page

`frontend/src/station` (TypeScript), from top to bottom: the welcome scene, today's missions and the
next lesson, four numbers, the Learning World, progress and badges, three recommendations, and a
question box for Pip. Everything on it comes from the API.

- `Dashboard.tsx` has the panels. `nextUp()` decides which lesson "Continue" opens.
- `LearningWorld.tsx` is the map of floating islands. `world.ts` holds where each island stands (one
  layout for wide screens, one for phones) and works out its state from the learner's progress. The
  islands are drawn in 3D; each has an ordinary link on top, so keyboards, screen readers and
  touch work. Without WebGL, `IslandArt.tsx` draws them flat.
- `scene/` is the 3D part (React Three Fiber): `build.ts` (building blocks), `islands.ts` (what stands
  on each island), `World.tsx`, `Hero.tsx`, `Robot.tsx`. No image or model files: everything is
  made in code. Drawing stops while a scene is off the screen. Phones get a lighter version, and people
  who ask their device for less motion get a still picture. Add `?quality=high` or `?quality=low` to compare.
- `MiniQuiz.tsx` (`/quiz`) is the third daily mission: three questions, checked on the server.
- `errors.ts` explains common errors without the AI. "Run and explain" runs the code in the browser
  (Pyodide), never on the server.
- `useWins.ts` remembers the last XP, level and badges seen in this browser, so a new achievement is
  celebrated once.
- `npm run typecheck` checks the TypeScript files.

Server side: `backend/station.go` has `POST /api/academy/assistant` (same Claude settings and daily
limit as Ask Pip) and `GET /api/course/modules/{id}/quick` for quiz questions.

### Code editor

`frontend/src/editor/Monaco.tsx` is the Monaco editor with Python colours and suggestions, served
from this site. Ctrl/⌘ + Enter runs, adding Shift submits, and Ctrl+M lets Tab leave the editor.
Phones and tablets use the light editor in `academy/code.jsx`, because Monaco isn't made for touch.

### AI tutor ("Ask Pip")

Every lesson screen has an **Ask Pip** button. Pip sees the lesson, the
current exercise with its answer (and, for coding tasks, the model solution
and the learner's code and failing tests) and gives hints, not answers. It
streams its reply and keeps one conversation per exercise.

- Model: `claude-opus-5-5` at low effort, with server-side refusal fallback.
- Limits: 30 tutor messages per learner per day, and 200 for all learners together
  (`TUTOR_SERVER_LIMIT=500` changes that). Both reset at midnight on the server. Failed replies are
  given back; replies the learner stops are not, because they still cost money.
- Sign-in: the server uses an `ant auth login` profile or `ANTHROPIC_API_KEY`.
  Replies are billed to that Claude Console account. Restart the server after
  signing in. `TUTOR=off` switches the tutor off.

### Practice Missions (coding practice)

`/practice` has 36 challenges: Easy, Medium and Hard in each of 12 topics,
covering seven exercise types (complete the code, fix the bugs, predict the
output, write a function, algorithm, optimize, build a small app). Each one has
a problem statement, requirements, examples, constraints, sample tests, hidden
tests, three progressive hints and a hidden reference solution.

- **Missions.** Each topic is a mission of three challenges, worth 10, 20 and
  30 XP. All numbers and states come from the learner's stored submissions. The
  rules are in `backend/practice_missions.go`.
  - *Chests*: a chest opens only when its three challenges are solved. The
    server checks this and pays 25 XP once (`xp_events`, reason `chest`).
  - *Locked missions*: algorithms, mathematics, NumPy and pandas, machine
    learning and AI open after 2 challenges in an earlier mission, or when the
    learner reaches that subject on the learning path. A mission that was
    started stays open. To open them all, remove the `Needs` values from
    `missionSetups`.
  - *Page*: `frontend/src/practice/` (MissionHero, MissionFilters,
    ProgressOverview, MissionCard, ChallengeItem, DifficultyBadge, RewardChest,
    XPNotification). The islands are 3D models in
    `frontend/src/station/scene/missions.ts`; `shots.ts` takes one picture of
    each in the browser, so only the top of the page runs live 3D.

- **Sandbox.** Learner code never runs in the Go server. Each Run or Submit
  starts a throwaway Docker container from `backend/runner` (Python 3.12 with
  NumPy, pandas, scikit-learn and pytest) with no network, a read-only file system, an
  unprivileged user, no capabilities, 256 MB of memory, one CPU, 64 processes
  and a time limit. At most 3 run at once, and one per learner. Build the image
  once: `docker build -t academy-runner:2 backend/runner`. Without it, Run and
  Submit are switched off; code is never run anywhere else.
- **Run** checks the sample tests; **Submit** checks every test. Both are
  stored in `practice_submissions` with the code, results, output and time.
- **Rewards.** First solve: Easy +10, Medium +20, Hard +30 XP. There are five
  weekly coding missions, six coding badges and a daily coding streak.
- **Progress** (`/practice/progress`): solved by difficulty, success rate,
  streak, average time to solve, weak topics, personal bests, activity.
- **AI coding assistant** ("Ask Pip" on each challenge) explains, hints,
  reviews code, finds logical errors, explains complexity and invents similar
  problems. It sees the reference solution but doesn't reveal full solutions
  until the challenge is solved. It shares the tutor's 30 messages a day.
- **Content.** Challenges live in `content/practice.py`. Run
  `python3 -I content/verify_practice.py .` (it runs every solution and starter
  in the sandbox and writes `backend/data/practice.json`), then
  `go run . -seed-content` to copy them into PostgreSQL.
- Limitation: tests run in the same Python process as the learner's code, so
  a determined learner could fake a pass. The sandbox protects the server, not
  the scores; secure learner sign-in comes in a later phase.

### Python Programming course

`/course` is a structured course: 16 modules over 36 weeks (2 hours a day),
from "What is Python?" to Python for AI, plus a 15-project track. Modules 01
(**Introduction to Python**), 02 (**Python Syntax and Variables**: syntax,
comments, variables, naming rules, constants, multiple assignment, `print()`
and `input()`), 03 (**Python Data Types**: integers, floats, strings,
booleans, `None`, type checking, type conversion and type casting), 04
(**Python Operators**: arithmetic, assignment, comparison, logical, identity and
membership operators and operator precedence, with the Calculator project), 05
(**Python Strings**: creation, indexing, slicing, methods, formatting,
f-strings, searching and manipulation, with the Text Analyser project), 06
(**Conditional Statements**: boolean expressions, `if`, if-else, if-elif-else,
nested conditions, ternary operators and `match`-case, with the Cinema ticket
desk project), 07 (**Loops**: `while`, `for`, `range()`, `break`,
`continue`, `pass`, nested loops and loop `else`, with the Number guessing game
project), 08 (**Data Structures**: lists, tuples, sets, dictionaries,
indexing, slicing, their methods, nested structures and list comprehensions,
with the Student management system project), 09 (**Functions**: definitions,
calls, parameters, arguments, return values, defaults, keyword arguments,
`*args`, `**kwargs`, lambdas, scope and recursion, with the Simple quiz
application project), 10 (**Error Handling**: syntax, runtime and logical
errors, try-except, multiple exceptions, else, finally, raise and custom
exceptions, with the Expense tracker project), 11 (**File Handling**: opening,
reading, writing, appending and closing files, the with statement, CSV, JSON
and file management with os, with the Contact management system project), 12
(**Modules and Packages**: import, built-in modules, custom modules, packages,
pip, virtual environments and the standard library, with the File management
application project), 13 (**Object-Oriented Programming**: classes, objects,
constructors, attributes, methods, inheritance, encapsulation, polymorphism,
abstraction, magic methods and composition, with the Library management system
project), 14 (**Advanced Python**: iterators, generators, decorators,
closures, context managers, regular expressions, type hints, dataclasses and
functional programming, with the Banking application project), 15
(**Algorithms and Data Structures**: Big O, time and space complexity, linear
and binary search, sorting algorithms, stacks, queues, linked lists, trees,
hash tables, graphs and recursion, with the Algorithm visualizer project) and
16 (**Professional Python Development**: clean code, PEP 8, debugging,
logging, unit testing, pytest, Git and GitHub, project structure, dependency
management, API integration and software architecture, with the REST API
application project): all 16 modules are ready. In the testing lessons,
learners' tests are run against broken versions of the code and must catch
them. Each module opens once the one before it is completed.

- **Lessons** (`/course/lesson/{id}`), one per topic: objectives,
  introduction, definition, why it matters, how it works, syntax, a detailed
  explanation, 5 examples (run them in the browser; expected output and a
  line-by-line explanation), real-world uses, a comparison table, common
  mistakes, best practices and a summary. Examples that use `input()` have
  an editable **Typed input** box (one answer per line). Each example opens in
  the mission's editor. The coding exercises open in the lesson (`#practice/{task}`)
  or on a page of their own (`/course/task/{task}`); the quiz is `#quiz`.
- **Lesson text** supports `code`, **bold**, `- ` bullet lists, fenced code
  blocks and simple `| a | b |` tables (the first row is the header).
- **Typed input looks like a terminal** everywhere (browser runs, the sandbox
  and the content checker): `input("Name: ")` with `Ana` typed shows
  `Name: Ana` on one line. Quiz and exam questions about `input()` say what
  the user types, and input tasks' hidden tests rerun the whole program with
  other answers (`run_program("Bo\n")`), so a hard-coded answer fails.
- **Knowledge quiz** per lesson (9–10 questions, all seven types: multiple
  choice, fill in the blanks, predict the output, arrange code, find the
  error, write code, match). Instant feedback says why a wrong option is
  wrong. Wrong answers cost a heart until the quiz is passed. Pass with 80% to
  unlock the next lesson (+10 XP, +5 per answer right first time). Failing
  lists weak topics and offers a revision round on just those questions.
- **Coding exercises** per lesson: 5 easy, 5 intermediate, 3 advanced,
  2 debugging and 1 real-world task (10/20/30 XP), plus one challenge rated
  Beginner to Expert. Each has a description, requirements, input examples,
  expected output, constraints, sample tests and hidden tests. They run in the
  Coding Practice sandbox (typed `input()` included) and explain failing
  tests. A lesson is *mastered* with the quiz passed, 80% of its exercises
  and its challenge solved.
- **Module assessments** (open once every lesson quiz is passed): a
  20-question exam drawn from a 40-question pool and graded on the server
  (answers never reach the browser; +30 XP), a practical test of three
  programs with no hints or Pip (80% of tests across them; +30 XP) and a
  module project (+30 XP). A failed exam shows every answer explained, weak
  lessons and topics, revision rounds and a retake with new questions.
  Finishing all three completes the module (+50 XP), unlocks the next one and
  gives a printable certificate (`/course/certificate/{module}`).
- Course XP feeds the same streak, levels, missions, weekly goal and
  leaderboard; there are four course badges.
- **Content** is kept apart from the UI in `content/course/` (`outline.py`,
  one file per pair of lessons, one `mNN_assess.py` per module). Build it with
  `python3 content/course/build.py .`: it checks every lesson's structure,
  runs every example, output question, quiz solution, exercise solution and
  starter in the sandbox, each job in its own empty folder (9824 checks for
  all 16 modules), and writes
  `backend/data/course/python.json`. Then `cd backend && go run . -seed-content`
  copies it into PostgreSQL (`course_docs`). Progress is kept in
  `course_progress`, `course_attempts` and `course_exam_sessions`; course
  coding tasks share the practice submission tables but stay out of the
  Coding Practice stats.

## Light and dark mode

The sun/moon button is next to the language switch, and Settings has Light, Dark and Same as device.
The choice is saved in the browser (`academy-theme`); with no choice the site is dark. The two
3D scenes on the home page and the top of Practice Missions are dark in both modes.

- `frontend/src/theme.jsx` holds the buttons; a small script in `index.html` applies the saved mode
  before the first paint.
- Every colour is a `light-dark(light, dark)` token in `frontend/src/academy/academy.css` (and
  `legacy.css` for the roadmap pages). Use `bg-card`, not `bg-white`, for new cards.
- Certificates always print in light colours.

## Languages (English and Myanmar)

The language switch is in the sidebar, the phone header, Settings and the roadmap and tutorial
headers. The choice is saved in the browser (`academy-lang`); a browser set to Myanmar starts in
Myanmar. Changing it reloads the page.

- `frontend/src/i18n/runtime` wraps React's JSX runtime and translates the text and labels of each
  element. Components keep their English text. `code`, `pre`, `textarea` and anything marked
  `translate="no"` are left alone, so code and program output are never translated.
- `frontend/src/i18n/my/*.txt` hold the translations, one `English ⇒ Myanmar` per line. `#1` stands
  for a number, `$1` for any text, `\n` for a line break and `⧵` for a backslash the reader sees. Text without a line stays in English.
- `ui.txt` is the interface, `titles.txt` the unit, module, lesson and challenge titles, and
  `unit-01.txt` to `unit-19.txt` the lessons of units `u1` to `u19`. `projects.txt` holds the six projects. `course-NN.txt` holds one course module
  (lessons, quizzes, coding tasks, tests, project and exam); it is large, so the browser fetches it
  with the first page of that module. `course.txt` holds the wording several modules share, and is
  always loaded. `practice.txt` holds the 36 Coding Practice problems, `roadmap.txt` the
  roadmap tutorials and `challenges.txt` the 18 classic challenges. A new `.txt` file is picked up
  at the next build.
- `python3 content/check_myanmar.py` checks the files and lists untranslated text in the units and
  course modules that have a file, the practice problems, the tutorials and the classic challenges.
- All lessons, tutorials and problems are translated. Code, technical terms and the names of outside
  courses stay in English. New text without a translation is shown in English.
- Ask Pip sends `lang`, and the server asks Claude to reply in Myanmar.

## AI learning roadmap

A dynamic website for learning AI: a **React** frontend (Vite) and a **Go** backend API.
Learners pick a track, tick off topics and practical lessons, set weekly hours and get a
finish date. Progress is saved on the server, and the site shows how many learners
finished each lesson.

```
backend/                 Go API (standard library only, Go 1.22+)
  main.go                server, flags, serves the built frontend in production
  handlers.go            REST endpoints and validation
  store.go               progress storage (a JSON file; swap for a database later)
  roadmap.go             roadmap types; data embedded from data/roadmap.json
  data/roadmap.json      stages, topics, resources and lessons: edit content here
  handlers_test.go       API tests
frontend/                React app
  src/App.jsx            loads data, saves changes (optimistic, rolls back on error)
  src/api.js             API client and anonymous learner id
  src/router.jsx         tiny router for page URLs like /learn/math/2
  src/components/        Hero, RouteMap, LessonList, Stage (+ Lesson), CodeRunner, Pace, Tips
  src/components/Tutorial.jsx  tutorial pages: stage tabs, sidebar, example, quiz
  src/components/Challenges.jsx    challenge list, your points and rank, leaderboard
  src/components/ChallengePage.jsx solve a challenge, run tests, see and vote on solutions
  src/pyWorker.js        runs Python in the browser (Pyodide) for lessons
```

## Tutorial pages

Every topic has its own page at `/learn/{stage}/{n}` (for example `/learn/math/2`), and each
stage's practical lesson is at `/learn/{stage}/lesson`. Each page has stage tabs across the top,
a sidebar of the stage's topics with your progress, an "On this page" list on wide screens, a
short explanation, an **Example** box with **Run this code**, sometimes a note, and a **Test
yourself** question. Under the page are Previous, **Mark as done** and Next; marking a page ticks
the same topic on the roadmap. The roadmap, tutorials and challenges use the Python Academy colours
from `legacy.css`, with a light and a dark version.

Page content starts in `backend/data/roadmap.json`. Each topic has:

- `body`: the opening paragraphs, with `backticks` for code
- `sections`: more explanation, as `{heading, body}` ("How it works", "In practice")
- `example`: `code`, `lang`, and `runnable` for in-browser Python
- `note` (optional), `points` (key points) and `mistakes` (common mistakes)
- `quiz`: `question`, `options`, the index of the right `answer`, and `why`

Each stage's `lesson` has `title`, `minutes`, `setup`, `goal`, `steps`, `code`, `explain`
(how the code works), `expected` (what output to expect), `troubleshoot` and `next`. The home
page shows a short version of each lesson; its tutorial page shows all of it.
`go test` checks that every page and lesson is complete.

## PostgreSQL

The backend saves to PostgreSQL when `DATABASE_URL` is set, and to JSON files in `backend/data/`
when it isn't. It reads `backend/.env` on start (see `.env.example`), and creates its tables from
`backend/db/schema.sql` on start: `learners`, `done`, `solves`, `solutions` and `votes`.

One-time setup, as a PostgreSQL superuser (creates the `airoadmap` login and the `airoadmap`
and `airoadmap_test` databases, using the password in `.env`):

```bash
cd backend && psql -h localhost -p 5433 -d postgres -v pw="$(sed -n 's/^DB_PASSWORD=//p' .env)" -f db/setup.sql
```

Copy existing JSON progress into the database (safe to run twice):

```bash
cd backend && go run . -import
```

### Lesson content in the database

With PostgreSQL, the lesson content is stored in the database too, in the tables `tracks`, `stages`,
`topics`, `lessons` and `challenges`. The first time the server starts on an empty database, it
copies everything in from `data/roadmap.json` and `data/challenges.json`, then always serves
content from the database. Learner progress is never touched by this.

- **To edit content in the database**, change the rows (for example with `psql` or pgAdmin) and
  restart the server; content is read once at start-up.
- **To reload content from the JSON files** after editing them, run this once. It replaces all
  content rows in one transaction, then exits:

```bash
cd backend && go run . -seed-content
```

Without `DATABASE_URL`, content comes straight from the JSON files built into the server.

`go test ./...` runs against `TEST_DATABASE_URL` when it is set; that database is wiped by the
tests. Run `TEST_DATABASE_URL= go test ./...` to test the JSON file store instead.

## Coding challenges

`/challenges` lists 18 coding challenges, three per stage, at levels 1 (easy) to 4 (expert).
On a challenge page, **Sample tests** runs the tests the learner can see and **Attempt** also runs
hidden ones. Passing every test solves the challenge and earns points: 2, 4, 8 or 16 by level.
Points set a rank: Newcomer, Apprentice (4), Practitioner (16), Specialist (36), Expert (70) and
Master (120). Once solved, the learner can read everyone's solutions and vote for the best. The
leaderboard shows the top 20 by points (ties go to whoever got there first) under a nickname
the learner picks, or "Anonymous learner".

Challenges live in `backend/data/challenges.json`: `id`, `stage`, `title`, `level`,
`description` (paragraphs) and `starter` code. Their `tests` field is Python that calls
`check(name, fn, expected, hidden=False)` and `check_raises(name, fn, ExceptionType, hidden=False)`.
Numbers and NumPy arrays are compared with a small tolerance. Solves, solutions and votes are
saved in `data/progress.json` and `data/progress-solutions.json`.

**Scores can be faked.** Tests run in the learner's browser, so the server trusts the browser when it
says a challenge was solved. That is fine for practice, but don't award prizes on these scores without
running tests on the server.

## Run lessons in the browser

The first three lessons (pandas, NumPy, scikit-learn) run right on the page with
[Pyodide](https://pyodide.org), Python compiled to WebAssembly. Learners can edit the code,
press **Run** (or Ctrl/Cmd+Enter) and see printed output and matplotlib charts. Their edits
are kept in the browser; **Reset code** restores the original.

- Python runs in a Web Worker (`frontend/src/pyWorker.js`), so the page never freezes;
  **Stop** ends a run that takes too long. Runs happen one at a time, in order.
- The first run downloads Python from the jsDelivr CDN (about 10 to 30 seconds); later runs are fast.
- `pd.read_csv("https://...")` works because the worker fetches URLs for pandas.
- A lesson runs in the browser when `"runnable": true` in `backend/data/roadmap.json`;
  `"packages"` lists Pyodide packages to load. Lessons that need PyTorch, Hugging Face
  models or an API key have `"runnable": false` and a `"runNote"` that points to Google Colab.

## Requirements

- Go 1.22 or newer: https://go.dev/dl/
- Node.js 18 or newer (includes npm): https://nodejs.org/

## Run in development

Terminal 1, the API on http://localhost:8080:

```bash
cd backend && go run .
```

Terminal 2, the React app on http://localhost:5173 (calls to `/api` are forwarded to Go):

```bash
cd frontend && npm install && npm run dev
```

Open http://localhost:5173.

## Run tests

```bash
cd backend && go test ./...
```

## Build for production (one server)

```bash
cd frontend && npm run build
cd ../backend && go build -o airoadmap . && ./airoadmap
```

The Go server serves the built app from `../frontend/dist` and the API from `/api`,
all on port 8080. Only this computer can open it. To let phones and other computers on the same
network in, start it with `ADDR=:8080 ./airoadmap` and open `http://<this computer's address>:8080`.
Everyone on that network can then use the site and the AI tutor. Settings: `-addr` / `ADDR`, `-data` / `DATA_FILE`, `-static` / `STATIC_DIR`.

## API

| Method | Path | What it does |
|---|---|---|
| GET | `/api/academy/course` | The 19 units with their steps, and the stages |
| GET | `/api/academy/me?learner={id}&tz={zone}` | Learner summary: XP, level, streak, goals, missions, badges, 84 days of activity |
| GET | `/api/academy/lessons/{lid}?learner={id}` | The lesson screen (404 if not written yet, 403 if locked) |
| POST | `/api/academy/lessons/{lid}/wrong` | Body `{"learner"}`; costs a heart unless practising; 409 at zero |
| GET | `/api/practice?learner={id}&tz={tz}` | Challenge list, statuses, stats, missions with locks and chests, weekly missions |
| POST | `/api/practice/missions/{mid}/chest` | Body `{"learner", "tz"}`; opens a finished mission's chest, XP once; 409 while challenges are left |
| GET | `/api/practice/progress?learner={id}&tz={tz}` | Coding progress |
| GET | `/api/practice/challenges/{cid}?learner={id}` | One challenge (no solution or hidden tests) |
| GET | `/api/practice/challenges/{cid}/submissions?learner={id}` | Submission history |
| POST | `/api/practice/challenges/{cid}/run` | Body `{"learner", "tz", "code"}`; sample tests in the sandbox |
| POST | `/api/practice/challenges/{cid}/submit` | Same body; every test, XP on the first solve |
| POST | `/api/practice/challenges/{cid}/assistant` | Body `{"learner", "code", "messages"}`; streams like the tutor |
| GET | `/api/course?learner={id}` | Python course outline with lesson and module progress |
| GET | `/api/course/modules/{mid}?learner={id}` | A module: lessons, exam, practical test, project |
| GET | `/api/course/lessons/{lid}?learner={id}` | A lesson with its quiz and task cards (403 while locked) |
| POST | `/api/course/lessons/{lid}/quiz` | Body `{"learner", "tz", "correct", "total", "wrong"}`; pass at 80% |
| POST | `/api/course/lessons/{lid}/wrong` | A wrong quiz answer: lose a heart |
| POST | `/api/course/modules/{mid}/exam` | Body `{"learner"}`; starts an exam (20 questions, no answers) |
| POST | `/api/course/modules/{mid}/exam/submit` | Body `{"learner", "tz", "session", "answers"}`; graded on the server |
| GET | `/api/course/modules/{mid}/certificate?learner={id}` | Certificate for a completed module |
| GET | `/api/academy/tutor?learner={id}` | Tutor messages left today |
| POST | `/api/academy/lessons/{lid}/tutor` | Body `{"learner", "exercise", "attempt", "messages"}`; streams the reply as server-sent events; 429 over the daily limit |
| POST | `/api/academy/lessons/{lid}/complete` | Body `{"learner", "tz", "correct", "total"}`; 403 if locked; returns what was earned plus the new summary |
| GET | `/api/auth/session` | The signed-in account and its learner id, or `null` |
| POST | `/api/auth/signup`, `/signin` | Body `{"username", "password"}`; signing up also takes `"learner"` |
| POST | `/api/auth/signout` | Ends this session |
| POST | `/api/auth/password` | Body `{"current", "next"}`; signs out the other devices |
| GET | `/api/academy/notifications?learner={id}&tz={zone}` | Badges, levels, missions, worlds and streak, newest first |
| POST | `/api/academy/notifications/read` | Body `{"learner"}`; marks them as read |
| GET, POST | `/api/academy/miniquiz` | Today's three questions; post `{"learner", "tz", "module", "answers"}` |
| GET | `/api/academy/insights?learner={id}&tz={zone}` | Skills, quiz results, weak topics, history, recommended next steps |
| GET | `/api/projects?learner={id}&tz={zone}` | Real-world and course projects with status and the learner's own passed code |
| GET | `/api/academy/leaderboard?learner={id}&tz={zone}` | This week's XP, top 20 plus your row |
| GET | `/api/admin/overview?days=30&tz={zone}` | Instructor, admin: totals, each day, where learners get stuck (7, 30 or 90 days) |
| GET | `/api/admin/submissions?status=&kind=&page=` | Instructor, admin: newest submission of each learner to each challenge (`waiting`, `reviewed`, `all`; `projects`, `exercises`, `all`) |
| GET | `/api/admin/submissions/{id}` | Instructor, admin: code, test results and the task |
| PUT | `/api/admin/submissions/{id}/review` | Instructor, admin: body `{"verdict": "good" or "changes", "feedback"}` |
| GET | `/api/admin/users?q=&role=&page=` | Admin: accounts |
| PATCH | `/api/admin/users/{username}` | Admin: body `{"role", "suspended"}`, either one; 409 for yourself |
| GET, POST | `/api/admin/announcements` | Admin: list, or publish `{"title", "text", "days"}` (0 days: until removed) |
| DELETE | `/api/admin/announcements/{id}` | Admin: remove one |
| GET | `/api/admin/log` | Admin: the last 100 changes |
| GET | `/api/admin/content` | Instructor, admin: the choices for the forms (topics, courses, units, …) |
| GET | `/api/admin/content/{kind}?q=&group=&state=&page=` | Instructor, admin: items of a kind (`challenge`, `project`, `course`, `unit`, `lesson`, `pylesson`, `pytask`, `badge`) |
| GET | `/api/admin/content/{kind}/{id}` | Instructor, admin: the newest text, its state and history |
| GET | `/api/admin/content/{kind}/{id}/versions/{version}` | Instructor, admin: an older text, or `original` |
| PUT | `/api/admin/content/{kind}/{id}` | Body `{"doc", "publish", "base"}`; id `new` adds an item. Instructors save drafts, admins also publish. 409 if someone else saved since `base`, 422 with `problems` if the sandbox check fails |
| POST | `/api/admin/content/{kind}/{id}/check` | Instructor, admin: run the check without saving |
| POST | `/api/admin/content/{kind}/{id}/state` | Admin: body `{"state": "hidden", "shown" or "original", "base"}`; instructors may only send `discard` (delete the draft) |
| PUT | `/api/admin/translations` | Admin: body `{"texts": {"English": "Myanmar"}}`; empty text removes one |
| GET | `/api/translations` | Everyone: the Myanmar text added on the admin pages |
| GET | `/api/challenges` | Challenge list with how many solved each |
| GET | `/api/challenges/{cid}` | One challenge, with its starter code and tests |
| POST | `/api/learners/{id}/solves/{cid}` | Record a solve, body `{"code": "..."}` |
| GET | `/api/challenges/{cid}/solutions?learner={id}` | Everyone's solutions (403 until you solve it) |
| PUT | `/api/challenges/{cid}/solutions/{sid}/vote` | Body `{"learner": "...", "up": true}` |
| GET | `/api/leaderboard?learner={id}` | Top 20, plus your own row |
| GET | `/api/health` | Health check |
| GET | `/api/roadmap` | Tracks and stages with topics, resources and lessons |
| GET | `/api/stats` | Learner count and lesson completions per stage |
| GET | `/api/learners/{id}` | A learner's track, hours a week and done keys |
| PATCH | `/api/learners/{id}` | Change `track`, `hoursPerWeek` (1 to 80), `nickname` or `dailyGoal` (10, 20, 30 or 50) |
| PUT | `/api/learners/{id}/done/{key}` | Body `{"done": true}`; key is `found-0` (topic) or `found-L` (lesson) |
| DELETE | `/api/learners/{id}/done` | Clear all progress |

## Accounts

Nobody has to sign in: each browser makes a random learner id and keeps it in localStorage. An account
(`/account`, `backend/accounts.go`) attaches to that id, so progress made as a guest comes along.

- Passwords are stored as PBKDF2-SHA256 hashes (600,000 rounds, a salt each). Sessions last 30 days in an
  HttpOnly, SameSite=Lax cookie; the database holds only a hash of the token.
- Once a learner id belongs to an account, every request that names it needs that account's session
  (the `guard` around all routes). Without it the answer is 401 with `"signIn": true`.
- Guessing is limited per username and per address, in memory, for 15 minutes.
- **No password reset yet.** It needs an email address and a mail service.
- **Before going public, serve the site over HTTPS.** Over plain HTTP, passwords can be read on the way.

### Roles

An account is a **student**, an **instructor** or an **admin** (`backend/admin.go`). Create your account on the
site, then make it the first admin on the server. No web page can do this:

```bash
cd backend && ./airoadmap -make-admin <username>
```

| | Student | Instructor | Admin |
|---|---|---|---|
| Learn | yes | yes | yes |
| See the numbers, read and review submissions | | yes | yes |
| Write and check drafts of content | | yes | yes |
| Publish, hide and restore content, add Myanmar text | | | yes |
| Change roles, suspend accounts, publish announcements, read the log | | | yes |

- The server reads the role on every `/api/admin` request, so a change works at once.
- Admins can't change their own role or suspend themselves, so one admin always remains.
- Suspending signs the account out everywhere and keeps its progress. It stops the account, not the
  person: they can still learn as a guest.
- Admin answers never contain learner ids, because a guest's id opens that guest's progress.

### Editing content on the site

**Admin, Content** edits challenges, projects, courses, units, lessons, achievements, and the lessons and tasks of the
Python course (`backend/content.go`, `content_handlers.go`, `content_check.go`, `pytests.go`).

- Edits are versions in the table `content_versions`, laid over the built-in content. The files in `backend/data` and the
  seeded tables don't change, so `-seed-content` never removes an edit, and every item can go back to the original.
- Before anything goes live, the sandbox runs its new code: the solution must pass every test, the starter code must not,
  and the answers of questions must be what Python prints. Without the sandbox, code can only be saved as a draft.
- Publishing swaps in the new content at once, without a restart. This works for one server process. If you run several,
  restart the others after publishing.
- Hiding deletes nothing. Built-in units and courses, the capstone, and the Python course can't be hidden, because other
  parts need them. New courses appear on the Learning paths page below the 3D map, and once they have a lesson.
- New text is in English until someone adds the Myanmar text, on the same page under **Myanmar text**.
- If a later version of the site no longer fits an edit, the server leaves that edit out and says so in its log.
# learning_Platform
