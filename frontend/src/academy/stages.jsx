import { Bar } from "./ui.jsx";

// How far each stage is: done and total steps, and "done", "now" (open), or "locked".
export function stageStates(course, me) {
  const completed = new Set(me.completed), open = new Set(me.open);
  const byId = Object.fromEntries(course.units.map((u) => [u.id, u]));
  return Object.fromEntries(course.stages.map((s) => {
    const steps = s.units.flatMap((u) => byId[u].lessons.map((l) => l.id));
    const done = steps.filter((l) => completed.has(l)).length;
    const state = steps.length && done === steps.length ? "done" : done || steps.some((l) => open.has(l)) ? "open" : "locked";
    return [s.id, { done, total: steps.length, state, here: steps.includes(me.current) }];
  }));
}

export function StageBar({ st }) {
  return (
    <div className="flex items-center gap-3">
      <Bar value={st.done} max={st.total} label="Steps done" className="max-w-[260px]" />
      <span className="shrink-0 text-[15px] text-mute">{st.done} of {st.total} steps</span>
    </div>
  );
}
