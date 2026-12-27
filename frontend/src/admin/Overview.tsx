import { useState, type KeyboardEvent } from "react";
import { api } from "../api.js";
import { ErrorState, Skeleton, useLoad } from "../academy/kit.jsx";
import { fmt } from "../academy/ui.jsx";
import { locale } from "../i18n/index.js";
import { Link } from "../router.jsx";
import { Choice } from "./parts";

interface Day { date: string; active: number; lessons: number; solves: number; signups: number }
interface Data { days: number; totals: { learners: number; accounts: number; active: number; lessons: number; solves: number; waiting: number }; byDay: Day[]; hard: { id: string; title: string; learners: number; solved: number }[] }
type Measure = "active" | "lessons" | "solves" | "signups";
const MEASURES: [Measure, string][] = [["active", "Active learners"], ["lessons", "Lessons finished"], ["solves", "Challenges solved"], ["signups", "New accounts"]];

export default function Overview() {
  const [days, setDays] = useState(30);
  const [measure, setMeasure] = useState<Measure>("active");
  const [data, error, retry] = useLoad(() => api.admin.overview(days), [days]) as [Data | null, Error | null, () => void];
  if (error) return <ErrorState error={error.message} onRetry={retry} />;
  const t = data?.totals;
  return (
    <>
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
        <Choice label="Period" value={days} onChange={setDays} options={[[7, "7 days"], [30, "30 days"], [90, "90 days"]]} />
        {t && t.waiting > 0 && <Link to="/admin/submissions" className="btn btn-primary">{t.waiting === 1 ? "Review 1 project" : `Review ${t.waiting} projects`}</Link>}
      </div>
      {!data || !t ? <Skeleton shape="list">Loading the numbers…</Skeleton> : (
        <>
          <dl className="admin-stats card p-0">
            {([["Active learners", t.active], ["Lessons finished", t.lessons], ["Challenges solved", t.solves], ["All learners", t.learners], ["All accounts", t.accounts]] as [string, number][]).map(([k, v]) => (
              <div key={k}><dt>{k}</dt><dd className="tabular-nums">{fmt(v)}</dd></div>
            ))}
          </dl>
          <section className="card mt-5" aria-labelledby="days-h">
            <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
              <h2 id="days-h" className="card-title">Day by day</h2>
              <label><span className="sr-only">What to show</span>
                <select className="field" value={measure} onChange={(e) => setMeasure(e.target.value as Measure)}>{MEASURES.map(([m, text]) => <option key={m} value={m}>{text}</option>)}</select>
              </label>
            </div>
            <Bars days={data.byDay} measure={measure} label={MEASURES.find(([m]) => m === measure)![1]} />
          </section>
          <section className="card mt-5" aria-labelledby="hard-h">
            <h2 id="hard-h" className="card-title">Where learners get stuck</h2>
            {data.hard.length === 0 ? <p className="mt-2 text-mute">Nothing yet. Challenges that learners submit but don't solve will be listed here.</p> : (
              <ul className="mt-2 divide-y divide-line">
                {data.hard.map((h) => <li key={h.id} className="flex min-h-12 items-center justify-between gap-4 py-2"><span>{h.title}</span><span className="shrink-0 text-[15px] text-mute tabular-nums">{h.solved} of {h.learners} solved it</span></li>)}
              </ul>
            )}
          </section>
        </>
      )}
    </>
  );
}

// One bar per day. The number shows on hover and on focus; the table below
// holds them all.
function Bars({ days, measure, label }: { days: Day[]; measure: Measure; label: string }) {
  const [at, setAt] = useState<number | null>(null);
  const top = Math.max(1, ...days.map((d) => d[measure])), total = days.reduce((n, d) => n + d[measure], 0);
  const name = (d: Day) => new Date(d.date + "T12:00:00").toLocaleDateString(locale, { day: "numeric", month: "short" });
  if (total === 0) return <p className="py-10 text-center text-mute">Nothing in this period.</p>;
  const now = at === null ? null : days[at];
  const move = (e: KeyboardEvent) => {
    const step = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
    if (!step) return;
    e.preventDefault();
    setAt((i) => Math.min(Math.max((i ?? (step > 0 ? -1 : days.length)) + step, 0), days.length - 1));
  };
  return (
    <>
      <div className="bars" tabIndex={0} role="group" aria-label={`${label} per day. Use the arrow keys to read each day.`} onKeyDown={move} onBlur={() => setAt(null)} onPointerLeave={() => setAt(null)}>
        <span className="bars-top tabular-nums" aria-hidden="true">{fmt(top)}</span>
        {days.map((d, i) => <span key={d.date} className={`bars-day ${at === i ? "is-on" : ""}`} onPointerEnter={() => setAt(i)}><i style={{ height: `${(d[measure] / top) * 100}%` }} /></span>)}
        {now && <p className="bars-tip" style={{ left: `${((at! + 0.5) / days.length) * 100}%` }}><b className="tabular-nums">{fmt(now[measure])}</b> <span translate="no">{name(now)}</span></p>}
      </div>
      <div className="mt-2 flex justify-between text-sm text-mute" aria-hidden="true" translate="no"><span>{name(days[0])}</span><span>{name(days[days.length - 1])}</span></div>
      <p className="sr-only" role="status">{now && `${name(now)}: ${now[measure]}`}</p>
      <details className="mt-3">
        <summary className="link w-fit cursor-pointer">Show as a table</summary>
        <div className="mt-3 max-h-80 overflow-auto" tabIndex={0} role="region" aria-label="Day by day">
          <table className="admin-table"><thead><tr><th scope="col">Date</th>{MEASURES.map(([m, text]) => <th key={m} scope="col">{text}</th>)}</tr></thead>
            <tbody>{[...days].reverse().map((d) => <tr key={d.date}><th scope="row" translate="no">{name(d)}</th>{MEASURES.map(([m]) => <td key={m} className="tabular-nums">{d[m]}</td>)}</tr>)}</tbody></table>
        </div>
      </details>
    </>
  );
}
