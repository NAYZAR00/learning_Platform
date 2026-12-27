import { useEffect, useRef, useState } from "react";
import { api } from "../api.js";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { Notice, PageHeader, useLoad } from "./kit.jsx";
import { KIND, UNIT, unitProgress } from "./ui.jsx";
import { StageBar, stageStates } from "./stages.jsx";
import LearningWorld from "../station/LearningWorld.tsx";
import IslandArt from "../station/IslandArt.tsx";
import { WIDE } from "../station/world.ts";
import "../station/station.css";
import { ProjectRow } from "./Projects.jsx";
import { TOPIC_ICON } from "./Practice.jsx";

// The learning path: the 3D map of seven worlds, and below it the chosen stage
// with its subjects, units, coding challenges and projects.
// /path#math opens a stage; /path#u15 opens a unit inside its stage.
export default function LearningPath({ id, course, me }) {
  const [projects] = useLoad(() => api.projects(id), [id]);
  const now = course.units.find((u) => u.lessons.some((l) => l.id === me.current));
  const stageOf = (uid) => course.stages.find((s) => s.units.includes(uid));
  const read = () => {
    const h = location.hash.slice(1), unit = course.units.find((u) => u.id === h);
    return { unit, stage: unit ? stageOf(unit.id) : course.stages.find((s) => s.id === h) };
  };
  const [stage, setStage] = useState(() => (read().stage || stageOf(now?.id) || course.stages[0]).id);
  const [open, setOpen] = useState(() => new Set([read().unit?.id || now?.id]));
  const step = now?.lessons.find((l) => l.id === me.current);
  const detail = useRef(null);

  useEffect(() => {
    const show = () => {
      const at = read();
      if (!at.stage) return;
      setStage(at.stage.id);
      if (at.unit) setOpen((o) => new Set(o).add(at.unit.id));
      requestAnimationFrame(() => (at.unit ? document.getElementById(at.unit.id) : detail.current)?.scrollIntoView({ block: "start" }));
    };
    show();
    addEventListener("popstate", show);
    addEventListener("hashchange", show);
    return () => { removeEventListener("popstate", show); removeEventListener("hashchange", show); };
  }, []);

  const select = (s) => {
    setStage(s);
    history.replaceState(null, "", `/path#${s}`);
    detail.current?.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  };
  const toggle = (u) => setOpen((o) => { const n = new Set(o); if (!n.delete(u)) n.add(u); return n; });
  const s = course.stages.find((x) => x.id === stage);
  const more = course.stages.filter((x) => !WIDE.at[x.id]); // added on the admin pages: not on the map

  return (
    <>
      <PageHeader title="Learning paths"
        action={step && <Link to={`/lesson/${step.id}`} className="btn btn-primary">{me.lessonsDone ? "Continue learning" : "Start learning"}</Link>}>
        From your first line of Python to your own AI app. Each island is a world, and the paths show what it builds on. Choose one to see what's inside.
      </PageHeader>
      <LearningWorld course={course} me={me} projects={projects} selected={stage} onSelect={select} />
      {more.length > 0 && (
        <section className="mt-8" aria-labelledby="more-courses">
          <h2 id="more-courses" className="mb-3 text-xl">More courses</h2>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
            {more.map((x) => <a key={x.id} href={`#${x.id}`} aria-current={stage === x.id ? "true" : undefined} onClick={(e) => { e.preventDefault(); select(x.id); }} className="card flex items-center gap-4 p-3">
              <IslandArt id={x.id} icon={x.icon} className="h-16 w-24 shrink-0 rounded-xl" /><span className="min-w-0"><span className="block font-semibold">{x.title}</span><span className="block text-[15px] text-mute">{x.level}</span></span></a>)}
          </div>
        </section>
      )}
      <section ref={detail} className="mt-10 scroll-mt-20" aria-labelledby="stage-h" aria-live="polite">
        <StageDetail key={s.id} s={s} course={course} me={me} projects={projects} open={open} onToggle={toggle} />
      </section>
    </>
  );
}

function StageDetail({ s, course, me, projects, open, onToggle }) {
  const st = stageStates(course, me)[s.id];
  const needs = s.requires.map((r) => course.stages.find((x) => x.id === r));
  const units = s.units.map((u) => course.units.find((x) => x.id === u));
  const mine = s.id === "projects" ? projects?.projects || [] : (projects?.projects || []).filter((p) => p.needs.some((n) => s.units.includes(n)) && p.id !== "pj-capstone");
  return (
    <>
      <h2 id="stage-h" className="text-2xl">{s.title}</h2>
      <p className="mt-1 text-[17px] text-mute">{s.text}</p>
      <p className="mt-2 mb-4 flex flex-wrap gap-x-4 gap-y-1 text-[15px] text-mute">
        <span>Level: <span className="text-ink">{s.level}</span></span>
        {needs.length > 0 && <span>Builds on: {needs.map((n, i) => <span key={n.id}>{i > 0 && ", "}<a className="link" href={`#${n.id}`}>{n.title}</a></span>)}</span>}
      </p>
      {units.length > 0 && <StageBar st={st} />}
      {st.state === "locked" && <Notice icon="lock" className="mt-5">This world is locked. It opens when you finish the ones it builds on. You can look at what's inside.</Notice>}

      <div className={`mt-8 grid items-start gap-x-10 gap-y-8 ${s.topics.length ? "lg:grid-cols-[minmax(0,1fr)_300px]" : ""}`}>
        {units.length > 0 && (
          <div>
            <h3 className="mb-3 text-lg">Units</h3>
            <div className="flex flex-col gap-3">
              {units.map((u) => <Unit key={u.id} unit={u} course={course} me={me} open={open.has(u.id)} onToggle={() => onToggle(u.id)} />)}
            </div>
          </div>
        )}
        {s.topics.length > 0 && (
          <div>
            <h3 className="mb-3 text-lg">Subjects</h3>
            <ul className="divide-y divide-line border-y border-line">
              {s.topics.map((t) => (
                <li key={t.title} className="py-2.5">
                  <span className="block">{t.title}</span>
                  <span className="flex flex-wrap gap-x-4 text-[15px]">
                    {t.unit && <a href={`#${t.unit}`} className="link">Unit {course.units.find((u) => u.id === t.unit).number}</a>}
                    {t.module && <Link to={`/course/m/${t.module}`} className="link">Course module {Number(t.module.slice(4))}</Link>}
                  </span>
                </li>
              ))}
            </ul>
            {s.practice.length > 0 && (
              <>
                <h3 className="mt-7 mb-3 text-lg">Coding challenges</h3>
                <ul className="flex flex-col gap-1">
                  {s.practice.map((p) => (
                    <li key={p}><Link to={`/practice?topic=${p}`} className="-mx-3 flex min-h-11 items-center gap-3 rounded-xl px-3 hover:bg-card">
                      <Icon name={TOPIC_ICON[p]} size={20} className="shrink-0 text-mute" /><span className="flex-1">{PRACTICE[p]}</span><Icon name="chevron" size={16} className="text-mute" />
                    </Link></li>
                  ))}
                </ul>
              </>
            )}
          </div>
        )}
      </div>

      {mine.length > 0 && (
        <div className="mt-8">
          <h3 className="mb-3 text-lg">{units.length ? "Build something with it" : "Six projects, easiest first"}</h3>
          <ul className="card divide-y divide-line p-0">{mine.map((p) => <ProjectRow key={p.id} p={p} course={course} me={me} />)}</ul>
        </div>
      )}
    </>
  );
}

const PRACTICE = {
  fundamentals: "Python Fundamentals", types: "Variables and Data Types", conditionals: "Conditional Statements", loops: "Loops", collections: "Lists and Dictionaries", functions: "Functions",
  oop: "Object-Oriented Programming", algorithms: "Algorithms and Data Structures", math: "Mathematics for AI", data: "NumPy and Pandas", ml: "Machine Learning", ai: "AI and Deep Learning",
};

function Unit({ unit: u, course, me, open, onToggle }) {
  const completed = new Set(me.completed), can = new Set(me.open);
  const c = UNIT[u.color], n = unitProgress(u, completed), done = n === u.lessons.length;
  const waits = !n && !u.lessons.some((l) => can.has(l.id));
  const missing = (u.requires || []).map((r) => course.units.find((x) => x.id === r)).filter((x) => unitProgress(x, completed) < x.lessons.length);
  return (
    <section id={u.id} aria-labelledby={`${u.id}-h`} className="card scroll-mt-20 p-0">
      <h4 id={`${u.id}-h`} className="font-semibold">
        <button type="button" aria-expanded={open} aria-controls={`${u.id}-steps`} onClick={onToggle}
          className="flex w-full items-center gap-4 rounded-2xl p-4 text-left transition-colors hover:bg-page">
          <span className={`grid size-11 shrink-0 place-items-center rounded-xl text-lg ${done ? `${c.bg} text-on-color` : waits ? "bg-locked text-mute" : `${c.soft} ${c.ink}`}`}>
            {done ? <Icon name="check" size={22} strokeWidth={2.6} /> : u.number}
          </span>
          <span className="min-w-0 flex-1">
            <span className="block text-[17px] leading-snug">{u.title}</span>
            <span className="mt-0.5 block text-[15px] font-normal text-mute">{u.description}</span>
          </span>
          {waits ? <span className="shrink-0 text-mute"><Icon name="lock" size={18} /><span className="sr-only">Locked</span></span>
            : <span className="shrink-0 text-[15px] font-normal text-mute tabular-nums">{n}/{u.lessons.length}<span className="sr-only"> steps done</span></span>}
          <Icon name="chevron" size={18} className={`shrink-0 text-mute transition-transform ${open ? "-rotate-90" : "rotate-90"}`} />
        </button>
      </h4>
      {open && (
        <div id={`${u.id}-steps`} className="border-t border-line p-2 sm:px-3">
          {waits && missing.length > 0 && (
            <p className="flex items-start gap-2 px-2 py-2 text-[15px] text-mute sm:px-3"><Icon name="lock" size={16} className="mt-1 shrink-0" />
              <span>Opens when you finish: {missing.map((m, i) => <span key={m.id}>{i > 0 && ", "}<a className="link" href={`#${m.id}`}>{m.title}</a></span>)}</span></p>
          )}
          <ol>{u.lessons.map((l) => <Step key={l.id} lesson={l} color={c} done={completed.has(l.id)} open={can.has(l.id)} current={l.id === me.current} />)}</ol>
        </div>
      )}
    </section>
  );
}

function Step({ lesson: l, color, done, open: startable, current }) {
  const k = KIND[l.kind], open = (done || startable) && l.ready;
  const note = !l.ready ? "Coming soon" : l.kind === "lesson" ? null : k.label;
  const row = (
    <>
      <span className={`grid size-9 shrink-0 place-items-center rounded-full ${done ? `${color.bg} text-on-color` : startable ? "bg-primary text-on-primary" : "bg-locked text-mute"}`}>
        <Icon name={done ? "check" : open ? k.icon : "lock"} size={18} strokeWidth={done ? 2.6 : 2} />
      </span>
      <span className="min-w-0 flex-1">
        <span className={`block ${current ? "font-semibold" : ""}`}>{l.title}</span>
        {note && <span className="block text-sm text-mute">{note}</span>}
      </span>
      {done ? <span className="shrink-0 text-[15px] text-blue-ink">Practise again</span>
        : open ? <span className={`btn ${current ? "btn-primary" : "btn-white"} min-h-10 shrink-0 px-4`}>Start</span>
        : <span className="shrink-0 text-sm text-mute">+{l.xp} XP<span className="sr-only">, locked</span></span>}
    </>
  );
  const cls = "flex min-h-14 items-center gap-3 rounded-xl px-2 py-2 sm:px-3";
  return (
    <li>
      {open ? <Link to={`/lesson/${l.id}`} className={`${cls} transition-colors ${current ? "bg-blue-soft" : "hover:bg-page"}`} aria-current={current ? "step" : undefined}>{row}</Link>
        : <div className={cls}>{row}</div>}
    </li>
  );
}
