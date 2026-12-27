import { useState } from "react";
import { api } from "../api.js";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { ErrorState, Skeleton, useLoad } from "./kit.jsx";
import { Avatar, Bar, fmt, thisWeek } from "./ui.jsx";
import { locale } from "../i18n/index.js";

const date = (at) => new Date(at).toLocaleDateString(locale, { day: "numeric", month: "short" });

// Who the learner is and how the learning is going: activity, skills, quizzes,
// weak spots and what happened lately. Badges are on the Achievements page.
export default function Profile({ id, me }) {
  const [data, error, retry] = useLoad(() => api.insights(id), [id, me.xp]);
  return (
    <div className="flex flex-col gap-10">
      <header className="flex flex-wrap items-center gap-5">
        <Avatar name={me.name} size={84} />
        <div className="min-w-[200px] flex-1">
          <h1 className="text-2xl sm:text-3xl">{me.name}</h1>
          <p className="mt-2 mb-1.5 flex max-w-[360px] justify-between gap-3 text-[15px]"><span>Level {me.level}</span><span className="text-mute">{fmt(me.levelNext - me.xp)} XP to level {me.level + 1}</span></p>
          <Bar value={me.xp - me.levelStart} max={me.levelNext - me.levelStart} color="bg-blue" className="max-w-[360px]" label="Progress to the next level" />
        </div>
        <div className="flex flex-wrap gap-2"><Link to="/achievements" className="btn btn-white">Achievements</Link><Link to="/settings" className="btn btn-white">Edit profile</Link></div>
      </header>

      <dl className="grid grid-cols-2 gap-y-5 border-y border-line py-5 sm:grid-cols-4">
        <Number value={fmt(me.xp)} label="Total XP" />
        <Number value={<>{me.lessonsDone}<span className="text-base font-normal text-mute"> of {me.totalSteps}</span></>} label="Path steps" />
        <Number value={me.streak.current} label="Day streak" />
        <Number value={me.streak.longest} label="Longest streak" />
      </dl>

      {error ? <ErrorState title="Your statistics didn't load" error={error.message} onRetry={retry} /> : !data ? <Skeleton>Loading your statistics…</Skeleton> : (
        <>
          <Skills skills={data.skills} />
          <div className="grid grid-cols-1 items-start gap-10 lg:grid-cols-2"><Quizzes q={data.quizzes} /><Weak list={data.weak} /></div>
        </>
      )}
      <section aria-labelledby="act-h">
        <h2 id="act-h" className="mb-4 text-xl">Activity</h2>
        <div className="grid gap-4 lg:grid-cols-2"><Week me={me} /><Calendar me={me} /></div>
      </section>
      {data && <History items={data.history} />}
      <Classic id={id} />
    </div>
  );
}

const Number = ({ value, label }) => (
  <div className="flex flex-col-reverse px-1 sm:px-4 sm:not-first:border-l sm:not-first:border-line">
    <dt className="text-[15px] text-mute">{label}</dt><dd className="text-2xl font-semibold tabular-nums">{value}</dd>
  </div>
);

// One row per stage: how much is finished, and how well it went.
function Skills({ skills }) {
  return (
    <section aria-labelledby="skills-h">
      <h2 id="skills-h" className="text-xl">Skills</h2>
      <p className="mt-1 mb-4 text-mute">How much of each stage you've finished, and how many answers you got right.</p>
      <ul className="card divide-y divide-line px-5 py-1">
        {skills.map((s) => {
          const total = s.steps + s.coding, done = s.stepsDone + s.codingDone;
          return (
            <li key={s.stage}>
              <Link to={`/path#${s.stage}`} className="group grid items-center gap-x-6 gap-y-2 py-4 sm:grid-cols-[minmax(0,1.1fr)_minmax(0,1.4fr)_120px]">
                <span className="font-medium group-hover:text-blue-ink">{s.title}</span>
                <span className="block">
                  <Bar value={done} max={total} color={done === total ? "bg-green" : "bg-primary"} label={s.title} />
                  <span className="mt-1.5 flex flex-wrap gap-x-4 text-sm text-mute"><span>{s.stepsDone} of {s.steps} steps</span>{s.coding > 0 && <span>{s.codingDone} of {s.coding} challenges</span>}</span>
                </span>
                <span className="text-[15px] sm:text-right">{s.accuracy == null ? <span className="text-mute">No answers yet</span> : <span><b className="font-semibold tabular-nums">{s.accuracy}%</b> right</span>}</span>
              </Link>
            </li>
          );
        })}
      </ul>
    </section>
  );
}

function Quizzes({ q }) {
  return (
    <section aria-labelledby="quiz-h">
      <h2 id="quiz-h" className="text-xl">Quizzes and exams</h2>
      {q.taken === 0 ? <p className="mt-2 text-mute">No quizzes yet. Every lesson in the Python course ends with one. <Link to="/course" className="link">Open the course</Link></p> : (
        <>
          <p className="mt-1 mb-4 text-mute">Average score {q.average}%. You passed {q.passed} of {q.taken}.</p>
          <ul className="divide-y divide-line border-y border-line">
            {q.recent.slice(0, 6).map((r, i) => (
              <li key={i} className="flex min-h-12 items-center gap-3 py-2">
                <Icon name={r.passed ? "check" : "x"} size={18} strokeWidth={2.6} className={`shrink-0 ${r.passed ? "text-green" : "text-red"}`} title={r.passed ? "Passed" : "Not passed"} />
                <span className="min-w-0 flex-1"><span className="block">{r.title}</span><span className="block text-sm text-mute">{r.where}</span></span>
                <span className="font-semibold tabular-nums">{r.score}%</span>
              </li>
            ))}
          </ul>
        </>
      )}
    </section>
  );
}

function Weak({ list }) {
  return (
    <section aria-labelledby="weak-h">
      <h2 id="weak-h" className="text-xl">Worth another look</h2>
      {list.length === 0 ? <p className="mt-2 text-mute">Nothing right now. Lessons where you get less than 70% right will be listed here.</p> : (
        <>
          <p className="mt-1 mb-4 text-mute">These went less well. A second try helps the most here.</p>
          <ul className="divide-y divide-line border-y border-line">
            {list.map((w) => (
              <li key={w.to}><Link to={w.to} className="flex min-h-12 items-center gap-3 py-2 hover:text-blue-ink">
                <span className="min-w-0 flex-1"><span className="block">{w.title}</span><span className="block text-sm text-mute"><span>{w.where}</span>. <span>{w.reason}</span></span></span>
                <Icon name="chevron" size={16} className="shrink-0 text-mute" />
              </Link></li>
            ))}
          </ul>
        </>
      )}
    </section>
  );
}

const KINDS = { lesson: "book", challenge: "code", project: "cube", exam: "medal", goal: "target" };
function History({ items }) {
  const [all, setAll] = useState(false);
  return (
    <section aria-labelledby="hist-h">
      <h2 id="hist-h" className="text-xl">Learning history</h2>
      {items.length === 0 ? <p className="mt-2 text-mute">Nothing yet. <Link to="/path" className="link">Start your first lesson</Link></p> : (
        <>
          <ol className="mt-4 divide-y divide-line border-y border-line">
            {items.slice(0, all ? undefined : 6).map((h, i) => (
              <li key={i} className="flex min-h-12 items-center gap-3 py-2">
                <Icon name={KINDS[h.kind] || "star"} size={19} className="shrink-0 text-mute" />
                <span className="min-w-0 flex-1">{h.title}</span>
                <span className="shrink-0 text-[15px] text-yellow-ink tabular-nums">+{h.xp} XP</span>
                <time dateTime={h.at} className="w-16 shrink-0 text-right text-[15px] text-mute">{date(h.at)}</time>
              </li>
            ))}
          </ol>
          {items.length > 6 && <button type="button" className="btn btn-white mt-4" aria-expanded={all} onClick={() => setAll(!all)}>{all ? "Show less" : "Show more"}</button>}
        </>
      )}
    </section>
  );
}

// Classic challenges give no XP for a second solve, so they keep a list of their own.
function Classic({ id }) {
  const [list] = useLoad(() => Promise.all([api.learner(id), api.challenges()]).then(([l, all]) =>
    Object.entries(l.solved || {}).map(([cid, at]) => ({ cid, at, title: all.find((c) => c.id === cid)?.title || cid })).sort((a, b) => b.at.localeCompare(a.at))), [id]);
  if (!list?.length) return null;
  return (
    <section aria-labelledby="classic-h">
      <h2 id="classic-h" className="text-xl">Classic challenges you solved</h2>
      <ul className="mt-4 divide-y divide-line border-y border-line">
        {list.map((h) => (
          <li key={h.cid} className="flex min-h-12 items-center gap-3">
            <Icon name="check" size={18} className="shrink-0 text-green" strokeWidth={2.6} />
            <Link to={`/challenges/${h.cid}`} className="min-w-0 flex-1 hover:text-blue-ink hover:underline">{h.title}</Link>
            <span className="text-[15px] text-mute">{date(h.at)}</span>
          </li>
        ))}
      </ul>
    </section>
  );
}

// XP on each day of this week, against the daily goal.
function Week({ me }) {
  const days = thisWeek(me), goal = me.dailyGoal.target, top = Math.max(goal * 1.25, ...days.map((d) => d.xp));
  const total = days.reduce((n, d) => n + d.xp, 0);
  return (
    <section className="card flex flex-col" aria-labelledby="week-h">
      <div className="flex items-baseline justify-between gap-3">
        <h3 id="week-h" className="card-title">XP this week</h3><span className="text-[15px] text-mute">{fmt(total)} XP</span>
      </div>
      <div className="relative mt-5 flex min-h-[150px] flex-1 items-end gap-3">
        <div className="pointer-events-none absolute inset-x-0 border-t border-dashed border-locked-dark" style={{ bottom: `calc(24px + (100% - 24px) * ${goal / top})` }}>
          <span className="absolute right-0 bottom-0.5 text-xs text-mute">Goal {goal}</span>
        </div>
        {days.map((d) => (
          <div key={d.date} className="flex h-full flex-1 flex-col items-center justify-end" title={`${d.name}: ${d.xp} XP`}>
            <div className="flex w-full flex-1 items-end justify-center">
              <span className={`w-full max-w-8 rounded-t-md ${d.xp >= goal ? "bg-green" : "bg-blue"}`} style={{ height: `${(d.xp / top) * 100}%` }}><span className="sr-only">{d.name}: {d.xp} XP</span></span>
            </div>
            <span className={`h-6 pt-1 text-xs ${d.today ? "font-semibold" : "text-mute"}`} aria-hidden="true">{d.label}</span>
          </div>
        ))}
      </div>
    </section>
  );
}

// The last 12 weeks, one square per day, Monday at the top.
function Calendar({ me }) {
  const pad = (new Date(me.days[0].date + "T12:00:00Z").getUTCDay() + 6) % 7;
  const cells = [...Array(pad).fill(null), ...me.days], goal = me.dailyGoal.target;
  const shade = (d) => (d.xp === 0 ? (d.frozen ? "bg-blue" : "bg-locked") : d.xp < goal / 2 ? "bg-green/40" : d.xp < goal ? "bg-green/70" : "bg-green");
  const active = me.days.filter((d) => d.xp > 0).length;
  const key = (cls, label) => <span className="flex items-center gap-1.5"><span className={`size-3.5 rounded ${cls}`} />{label}</span>;
  return (
    <section className="card" aria-labelledby="cal-h">
      <div className="flex items-baseline justify-between gap-3">
        <h3 id="cal-h" className="card-title">Last 12 weeks</h3>
        <span className="text-[15px] text-mute">{active} active day{active === 1 ? "" : "s"}</span>
      </div>
      <div className="mt-5 grid grid-flow-col grid-rows-7 gap-1.5" style={{ gridTemplateColumns: `repeat(${Math.ceil(cells.length / 7)}, minmax(0, 1fr))` }}
        role="img" aria-label={`${active} active days in the last 12 weeks`}>
        {cells.map((d, i) => (d
          ? <span key={d.date} title={`${d.date}: ${d.xp} XP${d.frozen ? " (streak freeze)" : ""}`} className={`h-4 rounded ${shade(d)} ${d.date === me.today ? "ring-2 ring-ink ring-offset-1 ring-offset-card" : ""}`} />
          : <span key={`p${i}`} />))}
      </div>
      <div className="mt-4 flex flex-wrap gap-x-4 gap-y-1 text-sm text-mute">
        {key("bg-locked", "No XP")}{key("bg-green/40", "Some")}{key("bg-green", "Goal reached")}{key("bg-blue", "Freeze used")}
      </div>
    </section>
  );
}
