# Python Academy: improvement plan

December 2026. What was missing, what was decided, and where each part lives.
DESIGN.md covers the look; this file covers the curriculum and the product.

## 1. What the review found

**Curriculum**

| Area | Before | Decision |
|---|---|---|
| Python Foundations | Complete: 7 path units and course modules 1–13 | Keep. Link, don't rewrite |
| Advanced Python | Decorators, generators, iterators, algorithms, testing and APIs in course modules 14–16. **No databases** | New unit: Databases and APIs |
| Mathematics for AI | Vectors, matrices, derivatives, probability. **No statistics, eigenvectors, chain rule or gradient descent** | New unit: Statistics and Gradient Descent |
| Data Science | NumPy, pandas, cleaning, charts. **No grouping, outliers, correlation or exploratory analysis** | New unit: Exploring Data |
| Machine Learning | Workflow, metrics, overfitting, k-NN. **No regression, classification, trees, forests or clustering in depth** | New unit: Models in Practice |
| Deep Learning and AI | Neurons, training, tokens, attention. **No CNN, RNN, whole transformer, NLP or app building** | Two new units: Vision, Sequences and Transformers; Building AI Apps |
| Real-world Projects | One small project per course module. **None in automation, data, ML, chatbots or images; no capstone** | Six projects with hidden tests |

**Structure**

1. Four places to learn sat side by side with nothing to say how they fit together.
2. The path was one long line. Someone who knew functions still had to finish
   object-oriented programming before seeing a vector.
3. No levels, and prerequisites were never named.
4. Progress was split over three pages. No page answered "what am I weak at?"
5. Badges were a section at the bottom of the profile.
6. No place to just try Python.

## 2. The structure now

Learn → Practice → Challenge → Build → Master

- **Seven stages** (`backend/data/curriculum.json`) hold everything: path units,
  course modules, coding topics and projects, with a level and what each needs.
- **Prerequisites are per unit.** Finishing a unit opens every unit that needed
  only that one, so Data Science and Mathematics can be taken in either order.
- **One next step** is recommended, with the reason.

## 3. Pages

| Sidebar | Address | Purpose |
|---|---|---|
| Home | `/` | Next step, map, today's challenge, a recommendation, numbers, Pip |
| Learning paths | `/path` | The map: stages, units, steps, what is open and why |
| Courses | `/courses`, `/course`, `/roadmap` | The catalogue, the Python course and the AI tutorials |
| Playground | `/playground` | Write and run any Python |
| Coding challenges | `/practice` | Tested problems by topic and difficulty |
| AI tutor | `/pip` | Questions, homework, errors, quizzes, what to study |
| Projects | `/projects` | Real-world projects and the portfolio |
| Community | `/community` | Weekly leaderboard and shared solutions |
| Achievements | `/achievements` | Levels, missions, badges and what is next |
| Profile | `/profile` | Skills, quiz results, weak topics, history |
| Settings | `/settings` | Name, goal, language, appearance |

Old addresses keep working (`/leaderboard` opens Community).

## 4. Left out on purpose

- **Lessons on Python topics the course already teaches.** The map links to them.
- **Chat between learners.** It needs moderation, which the site doesn't have. Phases 7 and 8 below add both.
- **Uploading project files.** Projects are submitted as code and tested in the sandbox.
- **New libraries.** Everything uses what was already installed.

## 5. The game-inspired university: what is there, and what is missing

From the brief of 27 December 2026. The site keeps its own stack: **Go** for the server (the brief
suggests Node and Express "if compatible") and **Claude** for Pip (the brief says OpenAI). Changing
either would mean rebuilding what works.

| Phase | Works today | Missing |
|---|---|---|
| 1. Design system and shell | Tokens, 3D scenes, sidebar, phone tabs, search, notifications, account menu, themes, languages | Nothing |
| 2. Main pages | Home, 3D Learning Paths with zoom, course catalogue, Practice Missions, projects, profile, the three-panel mission screen for every lesson | Nothing |
| 3. Learning engine | Lessons, quizzes, exams, progress, module certificates, project tests | Certificates for the six learning path courses |
| 4. Playground | Monaco, run, stop, examples, typed input, saved in the browser; Docker sandbox for graded code | Reset, full screen, adjustable panels, saved programs on the server |
| 5. Gamification | XP, levels, streaks, badges, chests, weekly leaderboard | Coins, monthly and all-time rankings |
| 6. AI tutor | Questions, errors, homework, hints, English and Myanmar, daily limit | Nothing in the code. It answers once the server has a Claude sign-in or key |
| 7. Community and live updates | Leaderboard, shared solutions and votes | Boards, comments, reactions, public profiles, reports, live updates, coding together |
| 8. Administration | Roles, accounts, submission review, numbers, announcements, a log of changes; creating and editing courses, units, lessons, challenges, projects and achievements, with drafts, history and a sandbox check | Moderation (with phase 7) |
| 9. Testing and deployment | Go tests, type check, Myanmar check, one-server build | Browser tests kept in the project, versioned migrations, error log, a host |

**Order.** Roles (8) come before the community (7): boards can't open without someone who can
remove a post.

### API contracts for what is missing

Agreed shapes only. **None of these exist yet.** Errors are `{"error": "..."}` as everywhere else.

| Endpoint | Who | Answer or body |
|---|---|---|
| `GET /api/academy/leaderboard?period=week\|month\|all` | anyone | as today, for the chosen period |
| `GET /api/programs`, `PUT /api/programs/{id}`, `DELETE /api/programs/{id}` | the learner | `{id, title, code, updatedAt}` |
| `GET /api/boards/{board}/posts?before=`, `POST /api/boards/{board}/posts` | read: anyone, write: signed in | `{id, title, text, author, at, comments, reactions}` |
| `POST /api/posts/{id}/comments`, `PUT /api/posts/{id}/reactions/{kind}` | signed in | body `{text}` / none |
| `POST /api/posts/{id}/reports`, `POST /api/admin/reports/{id}` | signed in / admin, instructor | body `{reason}` / `{action: "keep"\|"remove"}` |
| `GET /api/live` (server-sent events) | the learner | `notification`, `leaderboard`, `post` events |

- **Coins** are a second kind of row in the XP history, with the same rule against paying twice. They
  need something to spend them on first, such as streak freezes.
- **Live updates** go one way, so server-sent events are enough. Only coding together needs WebSocket.
