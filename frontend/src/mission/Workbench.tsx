import { useEffect, useRef, useState, type ReactNode } from "react";
import { addOutput, runPython } from "../python.js";
import { HighlightEditor, Rich } from "../academy/code.jsx";
import { Icon } from "../academy/icons.jsx";
import { explainError } from "../station/errors";
import { trace, type Trace } from "./trace";
import StepView from "./StepView";

interface Piece { type: string; text: string }
export interface WorkbenchProps {
  code: string; onCode: (code: string) => void;
  start: string; // what Reset goes back to
  stdin?: string; // answers for input(), one per line
  label?: string;
  hint?: string;
  action?: { label: string; busy?: boolean; disabled?: boolean; onClick: () => void }; // for example Check
  onRan?: () => void;
  children?: ReactNode; // what the action found
}

// The right side of a mission: write Python, run it, and watch it run step by step.
export default function Workbench({ code, onCode, start, stdin = "", label = "Your code", hint, action, onRan, children }: WorkbenchProps) {
  const [out, setOut] = useState<Piece[] | null>(null);
  const [status, setStatus] = useState("");
  const [typed, setTyped] = useState(stdin.replace(/\n$/, ""));
  const [replay, setReplay] = useState<{ code: string; trace: Trace } | null>(null);
  const [showHint, setShowHint] = useState(false);
  const stop = useRef<(() => void) | null>(null);
  useEffect(() => () => stop.current?.(), []);
  const asks = /\binput\s*\(/.test(code), given = asks ? typed + "\n" : "";

  function run() {
    if (status || !code.trim()) return;
    setStatus("Starting Python…"); setOut([]);
    stop.current = runPython(code, [], (ev: Piece) => {
      if (ev.type === "status") setStatus(ev.text);
      if (ev.type === "out" || ev.type === "err" || ev.type === "img" || ev.type === "error") setOut((o) => addOutput(o ?? [], ev));
      if (ev.type === "done" || ev.type === "error") { setStatus(""); stop.current = null; onRan?.(); }
    }, "", false, given);
  }
  function steps() {
    if (status || !code.trim()) return;
    setStatus("Starting Python…"); setOut(null);
    stop.current = trace(code, given, setStatus, (t) => {
      setStatus(""); stop.current = null;
      if (t.steps.length > 1 || (t.steps.length && !t.error)) { setReplay({ code, trace: t }); onRan?.(); } else setOut([{ type: "error", text: t.error }]);
    });
  }
  if (replay) return <StepView code={replay.code} trace={replay.trace} onClose={() => setReplay(null)} />;

  const failed = out?.filter((p) => p.type === "error").pop(), why = failed && explainError(failed.text);
  return (
    <div className="flex flex-col gap-3">
      <div className="flex items-center gap-2">
        <h2 className="mr-auto text-[17px]">{label}</h2>
        {code !== start && <button type="button" className="btn btn-ghost min-h-10 px-3 text-sm" onClick={() => onCode(start)}>Reset code</button>}
      </div>
      <HighlightEditor value={code} onChange={onCode} onRun={run} onSubmit={action ? action.onClick : run} label={label} minLines={9} />
      {asks && (
        <label className="block">
          <span className="eyebrow mb-1 block">Typed input (one answer per line)</span>
          <textarea className="field w-full font-mono text-sm" rows={2} value={typed} onChange={(e) => setTyped(e.target.value)} spellCheck={false} />
        </label>
      )}
      <div className="flex flex-wrap items-center gap-2">
        {status
          ? <button type="button" className="btn btn-white" onClick={() => stop.current?.()}><Icon name="x" size={18} /> Stop</button>
          : <button type="button" className={`btn ${action ? "btn-white" : "btn-primary"}`} onClick={run} disabled={!code.trim()}><Icon name="play" size={18} /> Run code</button>}
        {action && <button type="button" className="btn btn-primary" onClick={action.onClick} disabled={action.disabled || action.busy || !!status}>{action.busy ? "Checking…" : action.label}</button>}
        <button type="button" className="btn btn-ghost px-3" onClick={steps} disabled={!!status || !code.trim()}><Icon name="target" size={18} /> Step by step</button>
        {hint && <button type="button" className="btn btn-ghost px-3" onClick={() => setShowHint(!showHint)} aria-expanded={showHint}>{showHint ? "Hide hint" : "Show a hint"}</button>}
      </div>
      {showHint && hint && <div className="rounded-xl bg-yellow-soft p-3 text-[15px] text-yellow-ink"><Rich text={hint} /></div>}
      {children}
      <section aria-label="Output">
        <h3 className="eyebrow mb-1.5">Output</h3>
        <div className="mission-out" aria-live="polite" translate="no">
          {out?.map((p, i) => p.type === "img" ? <img key={i} src={`data:image/png;base64,${p.text}`} alt="Chart drawn by the program" className="max-w-full rounded-lg bg-white" /> : p.type === "error" && why ? null : <span key={i} className={p.type === "out" ? "" : "text-[#FFB3C0]"}>{p.text}</span>)}
          {why && <span className="text-[#FFB3C0]">{why.raw}</span>}
          {!out?.length && <span className="text-[#a9b6cc]" translate="yes">{status || (out ? "(nothing printed)" : "Run the code to see what it prints.")}</span>}
        </div>
        {why && (
          <div className="mt-2 rounded-xl bg-orange-soft p-3 text-[15px] text-orange-ink">
            <p className="font-semibold">{why.line ? `What went wrong on line ${why.line}` : "What went wrong"}</p>
            <p>{why.means}</p><p>{why.fix}</p>
          </div>
        )}
      </section>
    </div>
  );
}
