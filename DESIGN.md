# Python Academy: UI/UX audit and design system

December 2026. Part 1 is what was wrong before the redesign, found by opening every page
in dark and light mode, on a desktop and on a phone. Part 2 is the design that
answers it. Part 3 says where each piece lives in the code.

## 1. Audit

Severity: **A** stops or confuses beginners, **B** slows people down, **C** is polish.

### Navigation and structure

| # | Problem | Where | Sev. | Answer |
|---|---|---|---|---|
| 1 | Three different sites in one: a sci-fi home with its own menu, the learning pages with a sidebar, and the AI roadmap pages with a third header. The menu moved and changed its words as you clicked. | everywhere | A | One frame (sidebar, top bar, phone tabs) around every page |
| 2 | The AI roadmap, tutorials and classic challenges had no way back except the logo. | `/roadmap`, `/learn`, `/challenges` | A | Same frame, plus a small section menu |
| 3 | Names that don't explain themselves: "Command center", "Exploration hub", "Original AI roadmap". Nothing said how the Learning path differs from the Python course. | menu, home | A | Plain names, a one-line explanation of each on the home page and in Help |
| 4 | No way to find a lesson by name among hundreds of pages. | everywhere | A | Search, from the top bar or with `/` or Ctrl/Cmd+K |
| 5 | Breadcrumbs only in the course; Practice had a back link, others nothing. | inner pages | B | One breadcrumb component |

### Hierarchy and layout

| # | Problem | Where | Sev. | Answer |
|---|---|---|---|---|
| 6 | The home page held nine tabs, seven modules and a 3D room at once. The next lesson, the thing most visits are for, was a small row in a side panel. | home | A | One "continue" card first; everything else below it, in order |
| 7 | Path steps were unnamed circles. You had to open each one to learn what it was, then press Start: two clicks and a guess. | `/path` | A | Named steps; one click starts the lesson; only the current unit is open |
| 8 | Statistics came before the exercises, and the exercises started below the fold. | `/practice` | B | Next challenge first, then the list; numbers go last |
| 9 | The same streak and goal panel was repeated beside pages it had nothing to do with, such as Settings. | most pages | B | Only beside the path and the course |
| 10 | Course cards ended in a tiny run of topics joined by dots. | `/course` | B | Number, title, one sentence, progress |

### Look

| # | Problem | Where | Sev. | Answer |
|---|---|---|---|---|
| 11 | Five bright colours used as decoration, so none meant anything. The main button was green in light mode and cyan in dark mode, and sometimes blue. | everywhere | B | One action colour; the others each have one meaning |
| 12 | Nearly all text was bold or heavier, with capitals on menus, buttons and labels. Nothing stood out. | everywhere | B | Normal weight for reading; bold only for titles |
| 13 | Empty days, unselected circles and empty bars were almost black in dark mode and looked like holes. | streak, activity | C | A visible "empty" colour |
| 14 | The home page ignored light mode. | home | B | The 3D scene has a light version |

### Feedback and states

| # | Problem | Where | Sev. | Answer |
|---|---|---|---|---|
| 15 | A failed load left a red sentence and no way to retry. | practice, leaderboard, profile | A | Message, reason, "Try again" |
| 16 | Loading was one line of text, then the page jumped. | everywhere | C | Placeholders with the shape of the page |
| 17 | Settings gave no sign of unsaved changes, and "Saved." appeared far from the eye. | `/settings` | B | Save bar only when something changed; a short message on success |
| 18 | Leaving a quiz or an exam lost the answers without asking. | `/course/quiz`, `/course/exam` | A | The exam asks first. Lessons and their quizzes now keep your place instead |
| 19 | Dialogs let keyboard focus wander behind them; some ignored Escape. | lesson, exam, tutor | A | One dialog component |
| 20 | "Reset my progress" used a button that changed its words for three seconds. | `/roadmap` | B | A confirmation that says what will be cleared |
| 21 | XP, hearts, streaks and freezes were never explained. | everywhere | A | Help, from every page |
| 22 | New learners arrived with no introduction. | home | A | A welcome that asks where to begin and how much per day |
| 23 | A new badge was announced on the lesson's last screen and again in a window on the home page. | home | C | Announced once |

### Missing pieces

Added: search, help, welcome, breadcrumbs on all inner pages, skeletons, error and
empty states, confirmation dialogs, short messages (toasts), a "More" menu on phones, an
avatar link to the profile in the top bar, and a page of its own for Pip.

Later added: a notification list. It was first left out, because the home page already showed
everything new. With worlds that unlock and several devices per account, there is something to tell.

## 2. Design system

**Idea.** A journey through a world of floating islands. The two 3D scenes on the home page carry the
wonder; the panels around them are quiet glass, so that text stays easy to read.

**Colour.** Purple for actions. Every other colour has one meaning.

| Token | Light | Dark | Meaning |
|---|---|---|---|
| `page` / `side` | see `academy.css` | `#080D1B` / `#0B1020` | background / sidebar |
| `card` | near white | `#151D35` | surfaces |
| `ink` / `mute` | dark navy | `#F5F6FF` / `#A6B0C8` | text / secondary text |
| `primary` | deeper purple | `#9065FF` | buttons, progress, the current place |
| `blue`, `cyan` | deeper shades | `#428DFF`, `#39D9FF` | lessons and links; open worlds and code |
| `green` | deeper green | `#42D99A` | done, correct |
| `yellow`, `orange`, `red` | | | XP; streak and warnings; errors and hearts |

Each has a `-soft` background and an `-ink` text shade. Text pairs meet WCAG AA (4.5:1).

**Type.** Lexend for titles and Atkinson Hyperlegible Next for everything else, with Noto Sans
Myanmar for Myanmar. Atkinson was drawn so that `0 O`, `1 l I` and similar pairs can't be
confused, which matters to somebody typing code for the first time.
Sizes: 30 page title, 20 section, 17 card title and lesson text, 16 body, 14 secondary. Nothing below 13 except phone tab labels and calendar letters.

**Space and shape.** Steps of 4. 24 between sections, 20 inside cards. Radius 16 for cards, 12 for
controls, round for status dots. One soft shadow, only on things that float.

**Buttons.** `btn-primary` once per view, `btn-white` (outlined) for the rest, `btn-ghost` for quiet
actions, `btn-danger` to throw something away. 44 px high at least. Sentence case, starting with a verb.

**States.** Hover changes the background, focus draws a 3 px ring, pressed moves down 1 px, disabled fades.
Loading shows a skeleton, empty says what to do next, errors say what happened and offer to retry.

**Motion.** Mostly an answer to something the learner did: a dialog opens, a bar fills, a mission
is ticked off. On their own, only the islands and Pip move, slowly. All of it stops with "reduce motion".

**Words.** Say what the thing does. No capitals for emphasis, no in-house names.

**The Learning World.** Seven islands, one per stage, each with a landmark that says what it teaches: code
blocks, gears, solids, bar charts, a decision tree, a neural network, a launch pad. Green is finished,
purple is where you are, cyan is open, grey is locked. Glowing paths show what leads where. The
colour is never the only sign: every label also says it in words. `/path` uses the same map, where it can also be zoomed and dragged,
beside the full list of lessons.

**Glow.** Only for a state (the current place, an earned badge, an island) or the small icons on the
numbers. Never on text.

## 3. Where it lives

- `frontend/src/academy/academy.css`: tokens, buttons, cards, form fields
- `frontend/src/academy/kit.jsx`: Dialog, Confirm, toast, Skeleton, ErrorState, EmptyState, Crumbs, PageHeader
- `frontend/src/academy/Shell.jsx`: sidebar, top bar, phone tabs and "More"
- `frontend/src/academy/Search.jsx`, `Help.jsx`, `Welcome.jsx`
- `frontend/src/academy/stages.jsx`, `LearningPath.jsx`, `Projects.jsx`, `Playground.jsx`,
  `Community.jsx`, `Achievements.jsx`, `Profile.jsx`: the pages described in `PLAN.md`
- `frontend/src/academy/TopMenus.jsx`, `Missions.jsx`, `Account.jsx`: notifications and the profile menu, missions, accounts
- `frontend/src/station/`: home page, mini quiz, Pip's page and the 3D scenes
- `frontend/src/mission/`: the lesson screen; `mission.css` has its panels. The code panel is dark in both themes, and the yellow line in the replay is the only one that marks "next"
- `frontend/src/courses/`: the course catalogue (`/courses`); `catalog.ts` builds its list from the data every course already has
- `frontend/src/practice/`: the Practice Missions page and the reward notice; its islands and chests are in `station/scene/missions.ts`
- `frontend/src/admin/`: the admin pages (`/admin`), one file each; what each role can do is in `README.md`
- `frontend/src/admin/content/`: content editing. `schema.ts` describes the form of each kind of item, `Fields.tsx` draws it; to add a field, add it there and in `backend/content.go`
- `frontend/src/legacy.css`: the AI roadmap pages, on the same tokens
- `frontend/src/i18n/my/ui.txt`: the Myanmar text of all of the above

## 4. Final review

28 pages were opened by script at 1440 and 390 px, in dark mode (English) and light mode (Myanmar), and seven
of them at 1024 px. Checked on each: sideways scrolling, one main title, a name on every control, control
size, and text contrast of 4.5:1 (3:1 for large text).

Tried on a test copy: the mini quiz and its mission, signing up, out and in, a wrong password, a session
that ends while a page is open, and reading notifications.

Not tried: a screen reader, a real phone, or browsers other than Chromium.
