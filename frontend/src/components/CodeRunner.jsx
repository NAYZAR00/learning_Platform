import { useEffect, useRef, useState } from "react";
import { addOutput, runPython } from "../python.js";

// Editable Python with a Run button. Output and charts appear below.
export default function CodeRunner({ id, initial, packages, autoRun }) {
  const KEY = `ai-roadmap-code-${id}`;
  const [code, setCode] = useState(() => {
    try { return localStorage.getItem(KEY) ?? initial; } catch { return initial; }
  });
  const [out, setOut] = useState([]);       // [{type, text}]
  const [status, setStatus] = useState(""); // loading/running text
  const [running, setRunning] = useState(false);
  const [copied, setCopied] = useState("Copy");
  const stop = useRef(null);

  // Keep the learner's edits between visits.
  useEffect(() => {
    try { code === initial ? localStorage.removeItem(KEY) : localStorage.setItem(KEY, code); } catch {}
  }, [code]); // eslint-disable-line react-hooks/exhaustive-deps

  // "Try it Yourself" opens the editor and runs the example straight away.
  const started = useRef(false);
  useEffect(() => {
    if (autoRun && !started.current) { started.current = true; run(); }
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  const run = () => {
    setOut([]); setRunning(true); setStatus("Starting…");
    const t0 = performance.now();
    stop.current = runPython(code, packages, (ev) => {
      if (ev.type === "status") return setStatus(ev.text);
      if (ev.type === "done" || ev.type === "error") {
        setRunning(false);
        setStatus(ev.type === "done" ? `Finished in ${((performance.now() - t0) / 1000).toFixed(1)} s` : "");
        if (ev.type === "done") return;
      }
      setOut((o) => addOutput(o, ev));
    });
  };

  // Tab inserts four spaces instead of leaving the box; Ctrl/Cmd+Enter runs.
  const onKey = (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key === "Enter") { e.preventDefault(); if (!running) run(); return; }
    if (e.key !== "Tab" || e.shiftKey) return;
    e.preventDefault();
    const el = e.target, s = el.selectionStart;
    const v = code.slice(0, s) + "    " + code.slice(el.selectionEnd);
    setCode(v);
    requestAnimationFrame(() => { el.selectionStart = el.selectionEnd = s + 4; });
  };

  const copy = async () => {
    try { await navigator.clipboard.writeText(code); setCopied("Copied"); }
    catch { setCopied("Select the code to copy"); }
    setTimeout(() => setCopied("Copy"), 2000);
  };

  const lines = code.split("\n").length;

  return (
    <div className="code">
      <div className="cbar">
        <span>Runs in your browser</span>
        <div className="cbtns">
          {code !== initial && <button type="button" className="ghost" onClick={() => setCode(initial)}>Reset code</button>}
          <button type="button" className="ghost" onClick={copy}>{copied}</button>
          {running
            ? <button type="button" className="copy" onClick={() => stop.current?.()}>Stop</button>
            : <button type="button" className="copy" onClick={run}>Run ▶</button>}
        </div>
      </div>
      <textarea className="editor" spellCheck="false" aria-label="Python code" value={code}
        rows={Math.min(Math.max(lines, 8), 28)} onChange={(e) => setCode(e.target.value)} onKeyDown={onKey} />
      {(status || out.length > 0) && (
        <div className="output" aria-live="polite">
          {status && <p className="ostatus">{status}</p>}
          {out.map((o, i) =>
            o.type === "img"
              ? <img key={i} src={`data:image/png;base64,${o.text}`} alt="Chart made by the code" />
              : <pre key={i} className={o.type === "out" ? "" : "oerr"}>{o.text}</pre>
          )}
        </div>
      )}
    </div>
  );
}
