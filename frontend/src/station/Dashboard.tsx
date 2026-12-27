import { useEffect, useRef, type ReactNode } from "react";
import { animate, useReducedMotion } from "framer-motion";
import { Link } from "../router.jsx";
import { Icon } from "../academy/icons.jsx";
import { BadgeIcon, Bar, Ring, fmt } from "../academy/ui.jsx";
import IslandArt from "./IslandArt";
import type { ProjectList, Spot } from "./world";
import type { Me, Practice, PyCourse, UnitCourse } from "./types";

// The panels of the home page.

export interface Step { to: string; title: string; where: string; stage: string; icon: string; index: number; count: number; done: number; minutes: number; xp: number; level: string }

const MINUTES = { lesson: 5, challenge: 10, checkpoint: 5 };

// The next step on the learning path and in the Python course. Someone working
// through the course goes on there; everyone else goes on along the path.
export function nextUp(course: UnitCourse, me: Me, py: PyCourse | null): { now?: Step; other?: Step } {
  const finished = new Set(me.completed);
  const unit = course.units.find((u) => u.lessons.some((l) => l.id === me.current));
  let inPath: Step | undefined;
  if (unit) {
    const i = unit.lessons.findIndex((l) => l.id === me.current), stage = course.stages.find((s) => s.units.includes(unit.id))!;
    const left = unit.lessons.filter((l) => !finished.has(l.id));
    inPath = { to: `/lesson/${me.current}`, title: unit.lessons[i].title, where: unit.title, stage: stage.id, icon: stage.icon, index: i + 1, count: unit.lessons.length, done: unit.lessons.length - left.length,
      minutes: left.reduce((n, l) => n + MINUTES[l.kind], 0), xp: unit.lessons[i].xp, level: stage.level };
  }
  let inCourse: Step | undefined;
  const m = py?.course.modules.find((x) => x.lessons.some((l) => py.lessons[l.id]?.unlocked && !py.lessons[l.id].quizPassed));
  if (py && m) {
    const i = m.lessons.findIndex((l) => py.lessons[l.id]?.unlocked && !py.lessons[l.id].quizPassed), passed = m.lessons.filter((l) => py.lessons[l.id]?.quizPassed).length;
    inCourse = { to: `/course/lesson/${m.lessons[i].id}`, title: m.lessons[i].title, where: m.title, stage: m.number > 13 ? "advanced" : "foundations", icon: "book", index: i + 1, count: m.lessons.length, done: passed,
      minutes: (m.lessons.length - passed) * 20, xp: 0, level: m.number > 8 ? "Intermediate" : "Beginner" };
  }
  const started = !!py && Object.values(py.lessons).some((l) => l.quizPassed);
  return inCourse && (started || !inPath) ? { now: inCourse, other: inPath } : { now: inPath, other: inCourse };
}

// A number that counts up when it first appears.
function Count({ to, suffix = "" }: { to: number; suffix?: string }) {
  const ref = useRef<HTMLSpanElement>(null), from = useRef(0), still = useReducedMotion();
  useEffect(() => {
    const show = (v: number) => { if (ref.current) ref.current.textContent = fmt(Math.round(v)) + suffix; };
    if (still) { show(to); return; }
    const run = animate(from.current, to, { duration: 1.1, ease: "easeOut", onUpdate: show });
    from.current = to;
    return () => run.stop();
  }, [to, still, suffix]);
  return <><span ref={ref} aria-hidden="true" className="tabular-nums">0{suffix}</span><span className="sr-only">{fmt(to)}{suffix}</span></>;
}

export function Stats({ me, py }: { me: Me; py: PyCourse | null }) {
  const modules = py ? Object.values(py.modules) : [], finished = me.unitsDone + modules.filter((m) => m.completed).length;
  const left = me.dailyGoal.target - me.dailyGoal.today;
  const tiles: [string, string, ReactNode, string, ReactNode][] = [
    ["book", "var(--color-blue)", <Count to={finished} />, "Courses completed", <>of {19 + (modules.length || 16)} units and modules</>],
    ["chart", "var(--color-green)", <Count to={Math.floor((me.lessonsDone / me.totalSteps) * 100)} suffix="%" />, "Total progress", <>{me.lessonsDone} of {me.totalSteps} steps</>],
    ["bolt", "var(--color-yellow)", <Count to={me.xp} />, "Experience points", left > 0 ? <>{left} XP to today's goal</> : "Today's goal reached"],
    ["flame", "var(--color-orange)", <Count to={me.streak.current} />, "Day streak", me.streak.activeToday ? "You practised today" : me.streak.current ? "Finish a lesson to keep it" : "Finish a lesson to start"],
  ];
  return (
    <section aria-label="Your statistics" className="stats">
      {tiles.map(([icon, color, value, label, note]) => (
        <div key={label} className="card stat">
          <span className="stat-icon" style={{ color }}><Icon name={icon} size={22} /></span>
          <div className="min-w-0"><p className="stat-value">{value}</p><p className="leading-snug font-medium">{label}</p><p className="text-sm text-mute">{note}</p></div>
        </div>
      ))}
    </section>
  );
}

const about = (min: number) => (min < 90 ? <>About {min} minutes left</> : <>About {Math.round(min / 60)} hours left</>);

export function ContinueCard({ now }: { now?: Step }) {
  if (!now) {
    return (
      <section className="card" aria-labelledby="next-h">
        <h2 id="next-h" className="card-title">You've finished every lesson</h2>
        <p className="mt-1 mb-4 text-mute">Keep your skills fresh with a coding challenge.</p>
        <Link to="/practice" className="btn btn-primary">Go to the challenges</Link>
      </section>
    );
  }
  return (
    <section className="card" aria-labelledby="next-h">
      <h2 id="next-h" className="card-title mb-4">Continue learning</h2>
      <div className="flex gap-4">
        <IslandArt id={now.stage} icon={now.icon} className="h-24 w-28 shrink-0 rounded-xl" />
        <div className="min-w-0">
          <p className="text-[15px] text-mute">{now.where}</p>
          <p className="text-[17px] leading-snug font-semibold">{now.title}</p>
          <p className="mt-1 text-[15px] text-mute"><span>Lesson {now.index} of {now.count}</span><br /><span>{about(now.minutes)}</span></p>
        </div>
      </div>
      <Bar value={now.done} max={now.count} color="bg-primary" className="mt-4" label="Finished in this unit" />
      <Link to={now.to} className="btn btn-primary mt-4 w-full">Continue</Link>
    </section>
  );
}

export function ProgressPanel({ me, spots, py }: { me: Me; spots: Spot[]; py: PyCourse | null }) {
  const pct = Math.floor((me.lessonsDone / me.totalSteps) * 100);
  const modules = py ? Object.values(py.modules) : [], passed = modules.reduce((n, m) => n + m.lessonsPassed, 0), all = modules.reduce((n, m) => n + m.lessons, 0);
  const rows = [...spots.map((s) => ({ ...s, key: s.id })), ...(all ? [{ key: "py", title: "Python course", to: "/course", done: passed, total: all, state: passed === all ? "done" : "open" }] : [])];
  return (
    <section className="card p-6" aria-labelledby="prog-h">
      <div className="mb-5 flex items-baseline justify-between gap-3"><h2 id="prog-h" className="text-xl">Learning progress</h2><Link to="/profile" className="link">View details</Link></div>
      <div className="flex flex-col gap-6 sm:flex-row sm:items-center sm:gap-8">
        <div className="flex shrink-0 items-center gap-4 sm:flex-col">
          <Ring value={pct} max={100} size={128} stroke={11} color="var(--color-primary)" label={`${pct}% finished`}><span className="text-3xl font-semibold tabular-nums">{pct}%</span></Ring>
          <p className="text-[15px] text-mute">of the learning path</p>
        </div>
        <ul className="flex min-w-0 flex-1 flex-col">
          {rows.map((s) => (
            <li key={s.key}>
              <Link to={s.to} className="prog-row">
                <span className="flex min-w-0 items-center gap-2"><Icon name={s.state === "locked" ? "lock" : s.state === "done" ? "check" : "play"} size={15} className={`shrink-0 ${s.state === "done" ? "text-green" : s.state === "locked" ? "text-mute" : "text-primary"}`} /><span className={s.state === "locked" ? "text-mute" : ""}>{s.title}</span></span>
                <Bar value={s.done} max={s.total} color={s.state === "done" ? "bg-green" : "bg-primary"} label={s.title} />
                <span className="text-right text-[15px] text-mute tabular-nums">{s.done}/{s.total}</span>
              </Link>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}

// The newest badges, then the ones that come next.
export function Badges({ me }: { me: Me }) {
  const got = me.badges.filter((b) => b.earnedAt).sort((a, b) => b.earnedAt!.localeCompare(a.earnedAt!)), ahead = me.badges.filter((b) => !b.earnedAt);
  const show = [...got.slice(0, 3), ...ahead].slice(0, 6);
  return (
    <section className="card p-6" aria-labelledby="ach-h">
      <div className="mb-5 flex items-baseline justify-between gap-3"><h2 id="ach-h" className="text-xl">Achievements</h2><Link to="/achievements" className="link">See all</Link></div>
      <ul className="grid grid-cols-3 gap-x-3 gap-y-5">
        {show.map((b) => (
          <li key={b.id} className="flex flex-col items-center gap-1.5 text-center" title={b.description}>
            <BadgeIcon badge={b} size={68} />
            <span className={`text-[15px] leading-tight ${b.earnedAt ? "font-medium" : "text-mute"}`}>{b.title}</span>
            <span className="sr-only">{b.earnedAt ? "Earned" : "Not earned yet"}</span>
          </li>
        ))}
      </ul>
      <p className="mt-5 text-[15px] text-mute">{got.length} of {me.badges.length} earned</p>
    </section>
  );
}

const HARD = { easy: "Easy", medium: "Medium", hard: "Hard" } as Record<string, string>;
const TIME = { easy: 10, medium: 20, hard: 35 } as Record<string, number>;

export function Recommended({ me, course, step, practice, projects }: { me: Me; course: UnitCourse; step?: Step; practice: Practice | null; projects: ProjectList | null }) {
  const cards: { key: string; icon: string; color: string; kind: string; title: string; level: string; time: ReactNode; xp: number; to: string; go: string }[] = [];
  if (step) cards.push({ key: "l", icon: "book", color: "var(--color-blue)", kind: "Next lesson", title: step.title, level: step.level, time: <>About {step.to.startsWith("/course") ? 20 : 5} min</>, xp: step.xp, to: step.to, go: "Start the lesson" });
  if (practice) {
    // Today's challenge, or one that is still open after that is solved. Beginners get an easy one.
    const day = Math.floor(Date.parse(me.today) / 864e5), locked = practice.missions.filter((m) => m.locked).map((m) => m.id), open = practice.challenges.filter((c) => !locked.includes(c.category) && practice.stats.statuses[c.id]?.status !== "solved" && (me.level > 4 || c.difficulty === "easy"));
    const c = (open.length ? open : practice.challenges)[(day * 7) % (open.length || practice.challenges.length)];
    cards.push({ key: "c", icon: "code", color: "var(--color-cyan)", kind: "Coding challenge", title: c.title, level: HARD[c.difficulty], time: <>About {TIME[c.difficulty]} min</>, xp: c.xp, to: `/practice/c/${c.id}`, go: "Solve the challenge" });
  }
  // The first project that isn't built yet and whose units are done, else the first one.
  const units = new Set(course.units.filter((u) => u.lessons.every((l) => me.completed.includes(l.id))).map((u) => u.id));
  const left = projects?.projects.filter((p) => p.status !== "solved") || [], p = left.find((x) => (x.needs || []).every((n) => units.has(n))) || left[0];
  if (p) cards.push({ key: "p", icon: "cube", color: "var(--color-yellow)", kind: "Real-world project", title: p.title, level: HARD[p.difficulty], time: p.hours ? <>About {p.hours} {p.hours === 1 ? "hour" : "hours"}</> : null, xp: p.xp, to: `/projects/${p.id}`, go: "See the project" });
  return (
    <section aria-labelledby="rec-h">
      <h2 id="rec-h" className="mb-4 text-xl">Recommended for you</h2>
      <ul className="grid gap-4 md:grid-cols-3">
        {cards.map((c) => (
          <li key={c.key} className="card rec" style={{ "--tint": c.color } as React.CSSProperties}>
            <p className="flex items-center gap-2.5 text-[15px] font-medium"><span className="stat-icon !size-9" style={{ color: c.color }}><Icon name={c.icon} size={18} /></span>{c.kind}</p>
            <h3 className="mt-4 text-lg leading-snug">{c.title}</h3>
            <p className="mt-2 mb-5 flex flex-wrap gap-x-4 gap-y-1 text-[15px] text-mute">
              <span className="flex items-center gap-1.5"><Icon name="chart" size={15} /><span>{c.level}</span></span>
              {c.time && <span className="flex items-center gap-1.5"><Icon name="clock" size={15} /><span>{c.time}</span></span>}
              {c.xp > 0 && <span className="flex items-center gap-1 font-semibold text-yellow-ink"><Icon name="bolt" size={15} />{c.xp} XP</span>}
            </p>
            <Link to={c.to} className="btn btn-white mt-auto w-full">{c.go}</Link>
          </li>
        ))}
      </ul>
    </section>
  );
}
