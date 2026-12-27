import { useEffect, useRef, useState } from "react";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { fmt } from "./ui.jsx";

// Where each kind of mission is done.
const WHERE = {
  lessons: (me) => (me.current ? `/lesson/${me.current}` : "/path"), exercises: (me) => (me.current ? `/lesson/${me.current}` : "/path"),
  challenge: () => "/practice", quiz: () => "/quiz",
};
const HINT = {
  lessons: "Open your next lesson", exercises: "Every right answer in a lesson counts", challenge: "Pick any challenge you like", quiz: "Three quick questions",
};
const kind = (m) => m.id.replace(/\d+$/, "");

// Today's missions. The server ticks them when the work is done, so pressing
// an open one goes to the place where it can be done. One that was finished
// since the last look is celebrated once.
export default function MissionsCard({ me, className = "" }) {
  const key = `academy-missions:${me.today}`;
  const [fresh, setFresh] = useState([]);
  const done = me.missions.filter((m) => m.done);
  const ids = done.map((m) => m.id).join();
  const first = useRef(true);
  useEffect(() => {
    let seen = [];
    try { seen = JSON.parse(localStorage.getItem(key) || "[]"); localStorage.setItem(key, JSON.stringify(done.map((m) => m.id))); } catch { /* nothing to compare with */ }
    // Without this, React's double run of effects in development would clear it.
    if (first.current || ids) setFresh((f) => [...new Set([...f, ...done.map((m) => m.id).filter((id) => !seen.includes(id))])]);
    first.current = false;
  }, [ids]);
  const all = done.length === me.missions.length;
  return (
    <section className={`card ${className}`} aria-labelledby="missions-h">
      <div className="flex items-baseline justify-between gap-3">
        <h2 id="missions-h" className="card-title">Today's missions</h2>
        <span className="tabular-nums text-mute"><b className="font-semibold text-ink">{done.length}</b> / {me.missions.length}</span>
      </div>
      <div className="mt-3 grid grid-cols-3 gap-1.5" aria-hidden="true">{me.missions.map((m, i) => <span key={m.id} className={`h-1.5 rounded-full transition-colors duration-500 ${i < done.length ? "bg-green" : "bg-locked"}`} />)}</div>
      <ul className="mt-3 -mx-2 flex flex-col">
        {me.missions.map((m) => {
          const row = (
            <>
              <span className={`mission-box ${m.done ? "is-on" : ""} ${fresh.includes(m.id) ? "is-fresh" : ""}`}><Icon name="check" size={16} strokeWidth={3.2} /></span>
              <span className="min-w-0 flex-1">
                <span className={`block leading-snug font-medium ${m.done ? "text-mute line-through decoration-1" : ""}`}>{m.title}</span>
                <span className="block text-[15px] text-mute">{m.done ? "Done" : m.progress > 0 ? <><span className="tabular-nums">{fmt(m.progress)}</span> of {m.target} so far</> : HINT[kind(m)]}</span>
              </span>
              <span className={`shrink-0 text-[15px] font-semibold ${m.done ? "text-green-ink" : "text-yellow-ink"}`}>+{m.xp} XP</span>
            </>
          );
          return (
            <li key={m.id}>
              {m.done ? <div className="mission">{row}</div> : <Link to={WHERE[kind(m)](me)} className="mission is-open">{row}</Link>}
            </li>
          );
        })}
      </ul>
      <p className="mt-2 text-[15px] text-mute" role="status">{all ? "All three done. New missions come tomorrow." : "They tick themselves off when you've done the work."}</p>
    </section>
  );
}
