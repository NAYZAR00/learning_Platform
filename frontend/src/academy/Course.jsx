import { Suspense, lazy } from "react";
import { api } from "../api.js";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { Mascot } from "./brand.jsx";
import { EmptyState, ErrorState, Notice, PageHeader, Skeleton, useLoad } from "./kit.jsx";
import { Bar, UNIT } from "./ui.jsx";
import { StatusIcon } from "./Practice.jsx";
import { locale } from "../i18n/index.js";

// The Python Programming course: modules → lessons (reading, quiz, coding
// tasks, challenge) → module exam, practical test and project → certificate.

// Its own file, so that only the course page loads it.
const ModuleDock = lazy(() => import("../station/ModuleDock.tsx"));

const TINTS = ["green", "blue", "orange", "red", "yellow"];
export const moduleTint = (n) => UNIT[TINTS[(n - 1) % TINTS.length]];
const PROJECT_LEVEL = { Beginner: "green", Intermediate: "orange", Advanced: "red" };

// Something the course couldn't open. A locked page says what opens it; the rest can be tried again.
export function Problem({ error, onRetry, back = "/course", label = "Back to the course" }) {
  if (error.status !== 403 && error.status !== 404) return <ErrorState error={error.message} onRetry={onRetry} back={[back, label]} />;
  return (
    <div className="card">
      <EmptyState as="h1" mood="sleepy" title={error.status === 403 ? "Still locked" : "Not found"} action={<Link to={back} className="btn btn-primary">{label}</Link>}>{error.status === 403 ? error.message : "The course has no page at this address."}</EmptyState>
    </div>
  );
}

// ---------- /course ----------

export function CourseHome({ id }) {
  const [data, error, retry] = useLoad(() => api.pyCourse(id), [id]);
  if (error) return <Problem error={error} onRetry={retry} back="/" label="Go to the home page" />;
  if (!data) return <Skeleton>Loading the course…</Skeleton>;
  const c = data.course;
  const ready = c.modules.filter((m) => m.ready);
  const lessons = ready.flatMap((m) => m.lessons);
  const passed = lessons.filter((l) => data.lessons[l.id]?.quizPassed).length;
  const doneModules = c.modules.filter((m) => data.modules[m.id]?.completed).length;
  const current = ready.find((m) => data.modules[m.id]?.unlocked && !data.modules[m.id]?.completed);
  const nextLesson = current?.lessons.find((l) => !data.lessons[l.id]?.quizPassed);

  return (
    <>
      <PageHeader title={c.title}>{c.tagline}</PageHeader>

      {current && (
        <section className="card mb-10 flex flex-col gap-5 p-6 sm:flex-row sm:items-center" aria-labelledby="next-h">
          <div className="min-w-0 flex-1">
            <p className="text-mute">Module {current.number}</p>
            <h2 id="next-h" className="mt-0.5 text-2xl">{nextLesson ? nextLesson.title : "Exam, test and project"}</h2>
            <div className="mt-4 flex items-center gap-3">
              <Bar value={passed} max={lessons.length || 1} label="Lessons passed" className="max-w-[240px]" />
              <span className="shrink-0 text-[15px] text-mute">{passed} of {lessons.length} lessons</span>
            </div>
          </div>
          <Link to={nextLesson ? `/course/lesson/${nextLesson.id}` : `/course/m/${current.id}`} className="btn btn-primary">{nextLesson && !passed ? "Start learning" : "Continue learning"}</Link>
        </section>
      )}

      <section aria-labelledby="mods-h" className="mb-10">
        <div className="mb-4 flex items-baseline justify-between gap-3">
          <h2 id="mods-h" className="text-xl">Modules</h2>
          <span className="text-mute">{doneModules} of {c.modules.length} complete</span>
        </div>
        <ol className="card divide-y divide-line p-0">
          {c.modules.map((m) => <ModuleRow key={m.id} m={m} st={data.modules[m.id]} lessons={data.lessons} />)}
        </ol>
      </section>

      <Suspense fallback={<Skeleton shape="lines" />}><ModuleDock py={data} /></Suspense>

      <section aria-labelledby="about-h" className="mb-10">
        <h2 id="about-h" className="mb-4 text-xl">How the course works</h2>
        <div className="card">
          <ul className="flex flex-col gap-2.5">
            {[["book", `${c.modules.length} modules over ${c.weeks} weeks, if you study ${c.daily}.`],
              ["star", `Pass each lesson's quiz with ${c.passing}% to open the next lesson.`],
              ["medal", "Finish a module's exam, practical test and project to earn its certificate."]].map(([icon, text]) => (
              <li key={icon} className="flex gap-3"><Icon name={icon} size={22} className="mt-0.5 shrink-0 text-primary" /><span>{text}</span></li>
            ))}
          </ul>
          <More title="How you earn XP">
            <ul className="grid grid-cols-1 gap-x-8 sm:grid-cols-2">
              {Object.entries(c.rewards).map(([k, v]) => (
                <li key={k} className="flex items-center justify-between gap-3 border-b border-line py-2"><span>{k}</span><span className="shrink-0 text-yellow-ink">+{v} XP</span></li>
              ))}
            </ul>
            <p className="mt-3 text-[15px] text-mute">Course XP counts towards your streak, level, daily missions, weekly goal and the leaderboard. Quiz answers right first time give +5 XP each.</p>
          </More>
          <More title="Project ideas for after each module">
            <div className="grid grid-cols-1 gap-6 md:grid-cols-3">
              {["Beginner", "Intermediate", "Advanced"].map((lvl) => (
                <div key={lvl}>
                  <h3 className={`mb-1 font-sans ${UNIT[PROJECT_LEVEL[lvl]].ink}`}>{lvl}</h3>
                  <ul className="divide-y divide-line">
                    {c.projects.filter((p) => p.level === lvl).map((p) => (
                      <li key={p.title} className="py-2"><p>{p.title}</p><p className="text-sm text-mute">After Module {c.modules.find((m) => m.id === p.after)?.number}</p></li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </More>
        </div>
      </section>
    </>
  );
}

// A part of a card that opens when it's wanted.
function More({ title, children }) {
  return (
    <details className="group mt-5 border-t border-line pt-4">
      <summary className="flex min-h-8 cursor-pointer list-none items-center justify-between gap-3 rounded-lg font-semibold [&::-webkit-details-marker]:hidden">{title}<Icon name="chevron" size={18} className="rotate-90 text-mute transition-transform group-open:-rotate-90" /></summary>
      <div className="mt-3">{children}</div>
    </details>
  );
}

function ModuleRow({ m, st, lessons }) {
  const t = moduleTint(m.number);
  const passed = m.lessons.filter((l) => lessons[l.id]?.quizPassed).length;
  const open = m.ready && st?.unlocked;
  const row = (
    <>
      <span className={`grid size-12 shrink-0 place-items-center rounded-xl font-display text-xl ${st?.completed ? `${t.bg} text-on-color` : open ? `${t.soft} ${t.ink}` : "bg-locked text-mute"}`}>
        {st?.completed ? <Icon name="check" size={24} strokeWidth={2.6} /> : m.number}
      </span>
      <span className="min-w-0 flex-1">
        <span className="block font-display text-[17px] leading-snug font-semibold">{m.title}</span>
        <span className="mt-0.5 block text-[15px] text-mute">{m.summary}</span>
        {passed > 0 && !st?.completed && <Bar value={passed} max={m.lessons.length} color={t.bg} label="Lessons passed" className="mt-2.5 max-w-[240px]" />}
      </span>
      <span className="shrink-0 text-[15px] text-mute tabular-nums">{m.ready ? `${passed}/${m.lessons.length}` : "Coming soon"}</span>
      {m.ready && <Icon name={open ? "chevron" : "lock"} size={18} className="shrink-0 text-mute" />}
      {m.ready && !open && <span className="sr-only">Locked</span>}
    </>
  );
  const cls = "flex items-center gap-4 p-4 sm:px-5";
  return <li className="first:*:rounded-t-2xl last:*:rounded-b-2xl">{m.ready ? <Link to={`/course/m/${m.id}`} className={`${cls} transition-colors hover:bg-page`}>{row}</Link> : <div className={cls}>{row}</div>}</li>;
}

// ---------- /course/m/<module> ----------

export function ModulePage({ id, mid }) {
  const [data, error, retry] = useLoad(() => api.pyModule(id, mid), [id, mid]);
  if (error) return <Problem error={error} onRetry={retry} />;
  if (!data) return <Skeleton>Loading the module…</Skeleton>;
  const m = data.module, st = data.state, t = moduleTint(m.number);
  const attempts = data.exam?.attempts || [];
  const project = data.project[0];
  const next = m.lessons.find((l) => data.lessons[l.id].unlocked && !data.lessons[l.id].quizPassed);
  const state = (ok, text) => <span className={`shrink-0 text-[15px] ${ok ? "text-green-ink" : "text-mute"}`}>{text}</span>;

  return (
    <>
      <PageHeader title={m.title} crumbs={[["/course", "Python course"], [null, `Module ${m.number}`]]}
        action={st.completed ? <Link to={`/course/certificate/${m.id}`} className="btn btn-primary"><Icon name="medal" size={20} /> View your certificate</Link>
          : next && <Link to={`/course/lesson/${next.id}`} className="btn btn-primary">{st.lessonsPassed ? "Continue learning" : "Start learning"}</Link>}>
        {m.summary}
      </PageHeader>

      {!st.unlocked && <Notice icon="lock" className="mb-6">This module opens when you finish the one before it. You can look at what's inside.</Notice>}

      <section aria-labelledby="lessons-h" className="mb-10">
        <div className="mb-4 flex items-baseline justify-between gap-3">
          <h2 id="lessons-h" className="text-xl">Lessons</h2><span className="text-mute">{st.lessonsPassed} of {st.lessons} passed</span>
        </div>
        <ol className="card p-2">
          {m.lessons.map((l) => {
            const s = data.lessons[l.id], now = l.id === next?.id;
            const row = (
              <>
                <span className={`grid size-10 shrink-0 place-items-center rounded-full ${s.quizPassed ? `${t.bg} text-on-color` : now ? "bg-primary text-on-primary" : s.unlocked ? `${t.soft} ${t.ink}` : "bg-locked text-mute"}`}>
                  {s.mastered ? <Icon name="crown" size={18} /> : s.quizPassed ? <Icon name="check" size={18} strokeWidth={2.6} /> : s.unlocked ? l.number : <Icon name="lock" size={16} />}
                </span>
                <span className="min-w-0 flex-1">
                  <span className={`block ${now ? "font-semibold" : "font-medium"}`}>{l.title}</span>
                  <span className="flex flex-wrap gap-x-4 text-[15px] text-mute">
                    <span>{l.minutes} min</span>
                    {s.quiz && <span>Quiz {Math.round(s.quiz.best)}%</span>}
                    {s.solved > 0 && <span>{s.solved}/{s.tasks} exercises</span>}
                    {s.challenge && <span>Challenge solved</span>}
                  </span>
                </span>
                {s.mastered ? <span className="shrink-0 text-[15px] text-yellow-ink">Mastered</span> : s.unlocked ? <Icon name="chevron" size={18} className="shrink-0 text-mute" /> : <span className="sr-only">Locked</span>}
              </>
            );
            const cls = "flex min-h-16 items-center gap-3 rounded-xl px-3 py-2";
            return (
              <li key={l.id}>
                {s.unlocked ? <Link to={`/course/lesson/${l.id}`} className={`${cls} transition-colors ${now ? "bg-blue-soft" : "hover:bg-page"}`}>{row}</Link>
                  : <div className={cls} title="Pass the previous lesson's quiz first">{row}</div>}
              </li>
            );
          })}
        </ol>
        <p className="mt-3 text-[15px] text-mute">To master a lesson, pass its quiz with {data.passing}%, solve 80% of its exercises and finish its challenge.</p>
      </section>

      <section aria-labelledby="assess-h">
        <h2 id="assess-h" className="mb-1 text-xl">Finish the module</h2>
        <p className="mb-4 text-mute">{st.completed ? "Module complete! Your certificate is ready." : "Pass all three to earn 50 XP and a certificate."}</p>
        {!st.assessments && <Notice icon="lock" className="mb-4">Pass every lesson quiz in this module to open these.</Notice>}
        <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
          <div className="card flex flex-col gap-2">
            <h3 className="card-title flex items-baseline justify-between gap-2"><span>Module exam</span>{st.exam && state(st.examPassed, `${Math.round(st.exam.best)}%`)}</h3>
            <p className="text-[15px] text-mute">{data.exam.size} questions from every lesson. You need {data.passing}% to pass, and can retake it as often as you like.</p>
            {attempts.length > 0 && <p className="text-[15px]">{st.examPassed ? "Passed" : "Not passed yet"}, {attempts.length} attempt{attempts.length > 1 ? "s" : ""}</p>}
            {st.assessments && <Link to={`/course/exam/${m.id}`} className={`btn mt-auto ${st.examPassed ? "btn-white" : "btn-primary"}`}>{st.exam ? "Retake the exam" : "Start the exam"}</Link>}
          </div>
          <div className="card flex flex-col gap-2">
            <h3 className="card-title flex items-baseline justify-between gap-2"><span>Practical test</span>{st.assessments && state(st.testPassed, `${Math.round(st.testScore * 100)}%`)}</h3>
            <p className="text-[15px] text-mute">Three programs, no hints and no Pip. Your score is the share of tests you pass; you need {data.passing}%.</p>
            <ul className="mt-auto flex flex-col gap-1.5 pt-1">{data.test.map((tk) => <TaskRow key={tk.id} t={tk} locked={!st.assessments} />)}</ul>
          </div>
          <div className="card flex flex-col gap-2">
            <h3 className="card-title flex items-baseline justify-between gap-2"><span>Module project</span>{st.projectSolved && state(true, "Finished")}</h3>
            <p className="text-[15px] text-mute">A guided program that brings the whole module together.</p>
            {project && <ul className="mt-auto pt-1"><TaskRow t={project} locked={!st.assessments} /></ul>}
          </div>
        </div>
      </section>
    </>
  );
}

/** @param {{ t: any, locked?: boolean, to?: string }} props */
export function TaskRow({ t, locked, to = `/course/task/${t.id}` }) {
  const solved = t.status === "solved";
  const inner = (
    <>
      <StatusIcon status={t.status} size={20} />
      <span className="min-w-0 flex-1">{t.title}</span>
      {t.kind === "test" && t.status && !solved && <span className="text-[15px] text-mute">{Math.round(t.best * 100)}%</span>}
      {t.xp > 0 && <span className="shrink-0 text-[15px] text-mute">+{t.xp} XP</span>}
    </>
  );
  const cls = "flex min-h-12 items-center gap-2.5 rounded-xl border border-line px-3 py-2";
  return <li>{locked ? <span className={`${cls} text-mute`}>{inner}</span> : <Link to={to} className={`${cls} bg-card transition-colors hover:border-primary hover:bg-blue-soft`}>{inner}</Link>}</li>;
}

// ---------- /course/certificate/<module> ----------

export function Certificate({ id, mid }) {
  const [data, error, retry] = useLoad(() => api.pyCertificate(id, mid), [id, mid]);
  if (error) return <Problem error={error} onRetry={retry} back={`/course/m/${mid}`} label="Back to the module" />;
  if (!data) return <Skeleton>Loading your certificate…</Skeleton>;
  const date = new Date(data.completedAt).toLocaleDateString(locale, { day: "numeric", month: "long", year: "numeric" });
  return (
    <div className="flex flex-col items-center gap-4">
      <div className="certificate w-full max-w-[820px] rounded-2xl border-[6px] border-double border-primary bg-card p-8 text-center sm:p-12">
        <Mascot size={90} mood="happy" className="mx-auto" />
        <p className="mt-2 font-display font-semibold text-blue-ink">Python Academy</p>
        <h1 className="mt-4 text-3xl font-bold sm:text-4xl">Certificate of Completion</h1>
        <p className="mt-6 font-normal text-mute">This certifies that</p>
        <p className="mt-1 text-3xl font-bold text-blue-ink">{data.name || "A Python Academy learner"}</p>
        <p className="mt-4 font-normal text-mute">has completed</p>
        <p className="mt-1 text-2xl font-bold">Module {data.number}: {data.module}</p>
        <p className="mt-1 font-normal text-mute">of the Python Programming course</p>
        <div className="mx-auto mt-6 grid max-w-md grid-cols-2 gap-3">
          <div className="rounded-xl bg-page p-3"><p className="text-xs font-bold text-mute">Exam</p><p className="text-xl font-bold">{Math.round(data.examBest)}%</p></div>
          <div className="rounded-xl bg-page p-3"><p className="text-xs font-bold text-mute">Practical test</p><p className="text-xl font-bold">{Math.round(data.testScore)}%</p></div>
        </div>
        <p className="mt-6 font-medium">{date}</p>
        <p className="mt-1 font-mono text-xs text-mute">Certificate {data.code}</p>
      </div>
      <div className="flex gap-2 print:hidden">
        <button className="btn btn-primary" onClick={() => print()}>Print or save as PDF</button>
        <Link to={`/course/m/${mid}`} className="btn btn-white">Back to the module</Link>
      </div>
      <p className="max-w-md text-center text-sm font-normal text-mute print:hidden">Change the name on it in Settings.</p>
    </div>
  );
}
