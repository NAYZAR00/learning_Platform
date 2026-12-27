import { useEffect, useRef, useState } from "react";
import { Icon } from "../academy/icons.jsx";
import { highlight } from "../academy/code.jsx";
import type { Shown, Trace } from "./trace";

// A program replayed line by line: the line that runs next, and every value it has made so far.
export default function StepView({ code, trace, onClose }: { code: string; trace: Trace; onClose: () => void }) {
  const [at, setAt] = useState(0);
  const [playing, setPlaying] = useState(false);
  const { steps } = trace, last = steps.length - 1;
  const s = steps[at], before = steps[at - 1];
  const here = useRef<HTMLDivElement>(null);
  useEffect(() => { here.current?.scrollIntoView({ block: "nearest" }); }, [at]);
  useEffect(() => {
    if (!playing) return;
    if (at >= last) { setPlaying(false); return; }
    const t = setTimeout(() => setAt(at + 1), 900);
    return () => clearTimeout(t);
  }, [playing, at]);
  const go = (n: number) => { setPlaying(false); setAt(Math.min(last, Math.max(0, n))); };
  const old = new Map(before && before.fn === s.fn ? before.vars.map(([k, v]) => [k, JSON.stringify(v)]) : []);
  const end = s.line === 0;
  const out = trace.out.slice(0, end ? undefined : s.out);

  return (
    <div className="flex flex-col gap-3">
      <div className="flex items-center justify-between gap-2">
        <h2 className="text-[17px]">Step by step</h2>
        <button type="button" className="btn btn-white min-h-10 px-3 text-sm" onClick={onClose}>Back to the editor</button>
      </div>
      <div className="mission-code" translate="no" tabIndex={0} role="region" aria-label="The program">
        {code.trimEnd().split("\n").map((l, i) => (
          <div key={i} ref={i + 1 === s.line ? here : undefined} className={i + 1 === s.line ? "is-here" : ""}>
            <span aria-hidden="true">{i + 1}</span><code>{highlight(l)}{l === "" && " "}</code>
          </div>
        ))}
      </div>
      <div className="flex items-center gap-1.5">
        <button type="button" className="icon-btn" onClick={() => go(at - 1)} disabled={at === 0} aria-label="One step back" title="One step back"><Icon name="back" size={20} /></button>
        <button type="button" className="icon-btn" onClick={() => { if (at >= last) setAt(0); setPlaying(!playing); }} aria-label={playing ? "Pause" : "Play"} title={playing ? "Pause" : "Play"}><Icon name={playing ? "pause" : "play"} size={20} /></button>
        <button type="button" className="icon-btn" onClick={() => go(at + 1)} disabled={at === last} aria-label="One step forward" title="One step forward"><Icon name="chevron" size={20} /></button>
        <input type="range" className="mission-range" min={0} max={last} value={at} onChange={(e) => go(Number(e.target.value))} aria-label="Step" />
        <span className="shrink-0 text-sm text-mute tabular-nums">{at + 1}/{steps.length}</span>
      </div>
      <p className="text-[15px]" aria-live="polite">
        {end ? (trace.error ? "The program stopped with an error." : "The program has finished.") : s.fn ? `Next: line ${s.line}, inside ${s.fn}()` : `Next: line ${s.line}`}
      </p>
      {trace.error && end && <pre className="rounded-xl bg-red-soft p-3 font-mono text-sm whitespace-pre-wrap text-red-ink">{trace.error.trim()}</pre>}
      {at === last && trace.cut && <p className="rounded-xl bg-yellow-soft p-3 text-[15px] text-yellow-ink">The first {steps.length} steps are shown. The program goes on after this.</p>}
      <section aria-label="Values">
        <h3 className="eyebrow mb-1.5">Values</h3>
        {s.vars.length === 0 ? <p className="text-[15px] text-mute">No variables yet.</p> : (
          <ul className="flex flex-col gap-2">
            {s.vars.map(([name, v]) => <Value key={name} name={name} v={v} fresh={old.get(name) !== JSON.stringify(v)} />)}
          </ul>
        )}
      </section>
      <section aria-label="Printed so far">
        <h3 className="eyebrow mb-1.5">Printed so far</h3>
        <pre className="mission-out" translate="no">{out || <span className="text-[#a9b6cc]" translate="yes">Nothing yet</span>}</pre>
      </section>
    </div>
  );
}

// A list as numbered boxes, a dictionary as key and value, anything else as one box.
function Value({ name, v, fresh }: { name: string; v: Shown; fresh: boolean }) {
  const cells = v.items?.map((x, i) => [String(i), x]) ?? v.pairs, more = (v.n ?? 0) - (cells?.length ?? 0);
  return (
    <li className={`mission-value ${fresh ? "is-fresh" : ""}`}>
      <span className="flex items-baseline gap-2"><b className="font-mono" translate="no">{name}</b><span className="text-sm text-mute" translate="no">{v.t}</span>{fresh && <span className="ml-auto text-sm text-blue-ink">Changed</span>}</span>
      {cells ? (
        <span className="mt-1.5 flex flex-wrap gap-1.5" translate="no">
          {cells.map(([k, x], i) => <span key={i} className="mission-cell"><small>{k}</small><code>{x}</code></span>)}
          {cells.length === 0 && <span className="text-sm text-mute" translate="yes">Empty</span>}
          {more > 0 && <span className="self-center text-sm text-mute" translate="yes">{`and ${more} more`}</span>}
        </span>
      ) : <code className="mt-1 block font-mono text-[15px] break-all" translate="no">{v.v}</code>}
    </li>
  );
}
