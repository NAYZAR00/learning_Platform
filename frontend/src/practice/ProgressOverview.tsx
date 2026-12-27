import { useEffect, useState } from "react";
import { Ring } from "../academy/ui.jsx";
import type { Practice } from "../station/types";

// The learner's real numbers, from the server.
export function ProgressOverview({ data }: { data: Practice }) {
  const solved = data.missions.reduce((n, m) => n + m.solved, 0), total = data.missions.reduce((n, m) => n + m.total, 0);
  const count = (s: string) => data.missions.filter((m) => m.status === s).length;
  const pct = Math.round((solved / total) * 100);
  // The ring fills up from empty when the page opens.
  const [shown, setShown] = useState(0);
  useEffect(() => { const t = setTimeout(() => setShown(solved), 120); return () => clearTimeout(t); }, [solved]);
  return (
    <section className="overview" aria-labelledby="overview-h">
      <h2 id="overview-h" className="card-title">Your progress</h2>
      <div className="overview-body">
        <Ring value={shown} max={total} size={124} stroke={11} color="url(#overview-ink)" label={`${solved} of ${total} challenges solved`}>
          <span><span className="block font-display text-[28px] leading-none font-semibold tabular-nums">{pct}%</span><span className="mt-1 block text-sm text-mute">overall</span></span>
        </Ring>
        <svg width="0" height="0" className="absolute" aria-hidden="true"><defs><linearGradient id="overview-ink" x2="1" y2="1"><stop stopColor="#39D9FF" /><stop offset="1" stopColor="#A06BFF" /></linearGradient></defs></svg>
        <dl className="min-w-0 flex-1">
          {([["Completed", "done", "#42D99A"], ["In progress", "started", "#FFC857"], ["Not started", "new", "#7684A8"]] as const).map(([label, s, color]) => (
            <div key={s} className="flex items-center gap-2.5 py-1.5"><i className="size-2.5 shrink-0 rounded-full" style={{ background: color }} aria-hidden="true" /><dt className="flex-1 text-[15px]">{label}</dt><dd className="font-semibold tabular-nums">{count(s)}</dd></div>
          ))}
        </dl>
      </div>
      <p className="mt-3 text-[15px] text-mute">{solved} of {total} challenges solved</p>
    </section>
  );
}
