import { useState } from "react";
import { Check, Lock } from "lucide-react";
import { Link } from "../router.jsx";
import { Bar } from "../academy/ui.jsx";
import { MODULES, type ModuleId, type StationModule } from "./modules";
import type { PyCourse } from "./types";
import "./station.css";

function progress(m: StationModule, py: PyCourse | null) {
  const states = m.course.map((id) => ({ id, ...py?.modules[id] }));
  const total = states.reduce((n, s) => n + (s.lessons || 0), 0), passed = states.reduce((n, s) => n + (s.lessonsPassed || 0), 0);
  const open = states.filter((s) => s.unlocked);
  const go = open.find((s) => !s.completed) || open[0]; // where "Start lessons" leads
  return { total, passed, open: open.length > 0, done: total > 0 && states.every((s) => s.completed), go: go?.id };
}

// Python by topic: choose one, and see what it is and where to learn it.
export default function ModuleDock({ py }: { py: PyCourse | null }) {
  const [selected, onSelect] = useState<ModuleId>("basics");
  const m = MODULES.find((x) => x.id === selected)!;
  const p = progress(m, py);
  const first = py?.course.modules.find((x) => x.id === m.course[0]);
  // The module to work on now, for learners who can't open this one yet.
  const now = py?.course.modules.find((x) => py.modules[x.id]?.unlocked && !py.modules[x.id].completed);
  return (
    <section className="mb-10" aria-labelledby="topics-h">
      <h2 id="topics-h" className="mb-4 text-xl">Python by topic</h2>
      <div className="card p-0">
        <div className="st-cards" role="group" aria-label="Choose a topic">
          {MODULES.map((x) => {
            const s = progress(x, py);
            return (
              <button key={x.id} type="button" className="st-card" aria-pressed={x.id === selected} aria-label={x.title} onClick={() => onSelect(x.id)}>
                <x.icon size={22} strokeWidth={1.9} aria-hidden="true" />
                <span>{x.short}</span>
                {s.done ? <Check size={14} className="st-mark text-green" aria-hidden="true" /> : py && !s.open ? <Lock size={12} className="st-mark text-mute" aria-hidden="true" /> : null}
              </button>
            );
          })}
        </div>
        <div className="flex flex-col gap-5 border-t border-line p-5 sm:p-6 lg:flex-row lg:items-center" aria-live="polite">
          <div className="min-w-0 flex-1">
            <h3 className="text-lg">{m.title}</h3>
            <p className="mt-1 text-mute">{m.text}</p>
            <code className="mt-3 inline-block max-w-full overflow-x-auto rounded-lg bg-code px-3 py-1.5 font-mono text-sm whitespace-pre text-[#e8edf5]" translate="no">{m.sample}</code>
            {py && <div className="mt-4 flex items-center gap-3"><Bar value={p.passed} max={p.total} label="Lessons passed" className="max-w-[220px]" /><span className="shrink-0 text-[15px] text-mute">{p.passed} of {p.total} lessons</span></div>}
            {py && !p.open && first && <p className="mt-3 flex gap-2 text-[15px] text-mute"><Lock size={16} className="mt-1 shrink-0" aria-hidden="true" /><span>Module {first.number} opens when you finish the modules before it. Practice and quizzes are open now.</span></p>}
          </div>
          <div className="flex flex-wrap gap-2 lg:w-44 lg:flex-col">
            {p.open && p.go
              ? <Link to={`/course/m/${p.go}`} className="btn btn-white">{p.done ? "Review the lessons" : p.passed ? "Continue lessons" : "Start lessons"}</Link>
              : now ? <Link to={`/course/m/${now.id}`} className="btn btn-white">Go to Module {now.number}</Link> : <Link to="/course" className="btn btn-white">Open the course</Link>}
            <Link to={`/practice?topic=${m.topic}`} className="btn btn-white">Practise coding</Link>
            <Link to={`/pip?tab=quiz&topic=${m.id}`} className="btn btn-white">Quick quiz</Link>
          </div>
        </div>
      </div>
    </section>
  );
}
