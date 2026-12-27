import { useEffect, useState } from "react";
import { runPython } from "../python.js";
import { Icon } from "../academy/icons.jsx";
import { CodeView, Rich, inline } from "../academy/code.jsx";
import { glide } from "../academy/kit.jsx";
import { EnglishNote } from "../i18n/ui.jsx";

// The text of a Python course lesson.

const SECTIONS = [["intro", "Introduction"], ["definition", "Definition"], ["why", "Why it matters"], ["how", "How it works"],
  ["syntax", "Syntax"], ["explanation", "Detailed explanation"], ["examples", "Examples"], ["applications", "Real-world uses"],
  ["comparison", "Comparison"], ["mistakes", "Common mistakes"], ["best", "Best practices"], ["summary", "Summary"]];

export default function Reading({ lesson: L, onOpen }) {
  const h2 = "text-2xl";
  // A link to one section, such as #examples.
  useEffect(() => { if (SECTIONS.some(([k]) => `#${k}` === location.hash)) document.getElementById(location.hash.slice(1))?.scrollIntoView({ block: "start" }); }, []);
  return (
    <>
      <nav className="mission-jump" aria-label="On this page">
        {SECTIONS.map(([k, label]) => <button key={k} type="button" onClick={() => document.getElementById(k)?.scrollIntoView({ block: "start", behavior: glide() })}>{label}</button>)}
      </nav>
      <article className="flex min-w-0 flex-col gap-8">
        <EnglishNote text={L.intro} />
        <Section id="intro" title="Introduction" h2={h2}><Rich text={L.intro} className="prose-lesson" /></Section>
        <Section id="definition" title="Definition" h2={h2}><div className="rounded-xl bg-blue-soft p-5"><Rich text={L.definition} className="prose-lesson" /></div></Section>
        <Section id="why" title="Why it matters" h2={h2}><Rich text={L.why} className="prose-lesson" /></Section>
        <Section id="how" title="How it works" h2={h2}><Rich text={L.how} className="prose-lesson" /></Section>
        <Section id="syntax" title="Syntax" h2={h2}>
          <CodeView code={L.syntax.code.trimEnd()} />
          {L.syntax.notes?.length > 0 && <ul className="mt-3 flex list-disc flex-col gap-1 pl-5 font-normal marker:text-blue">{L.syntax.notes.map((n, i) => <li key={i}>{inline(n)}</li>)}</ul>}
        </Section>
        <Section id="explanation" title="Detailed explanation" h2={h2}>
          <div className="flex flex-col gap-4">
            {L.explanation.map((s, i) => (
              <div key={i}><h3 className="mb-1 text-lg font-bold">{s.heading}</h3><Rich text={s.body} className="prose-lesson" /></div>
            ))}
          </div>
        </Section>
        <Section id="examples" title={`Examples (${L.examples.length})`} h2={h2}>
          <div className="flex flex-col gap-5">{L.examples.map((e, i) => <Example key={i} n={i + 1} e={e} onOpen={onOpen} />)}</div>
        </Section>
        <Section id="applications" title="Real-world uses" h2={h2}>
          <ul className="grid grid-cols-1 gap-3 sm:grid-cols-2">
            {L.applications.map((a, i) => <li key={i} className="rounded-xl border border-line bg-card p-4"><p className="font-bold">{a.title}</p><Rich text={a.body} className="mt-1 font-normal text-mute" /></li>)}
          </ul>
        </Section>
        <Section id="comparison" title="Comparison" h2={h2}><Comparison c={L.comparison} /></Section>
        <Section id="mistakes" title="Common mistakes" h2={h2}>
          <div className="flex flex-col gap-4">
            {L.mistakes.map((x, i) => (
              <div key={i} className="card">
                <h3 className="font-bold">{x.title}</h3>
                <div className="mt-3 grid grid-cols-1 gap-3 md:grid-cols-2">
                  <div><p className="eyebrow mb-1 flex items-center gap-1 text-red-ink"><Icon name="x" size={14} strokeWidth={2.6} /> Wrong</p><CodeView code={x.wrong.trimEnd()} className="!p-3 text-[13px]" /></div>
                  <div><p className="eyebrow mb-1 flex items-center gap-1 text-green-ink"><Icon name="check" size={14} strokeWidth={2.6} /> Right</p><CodeView code={x.right.trimEnd()} className="!p-3 text-[13px]" /></div>
                </div>
                <Rich text={x.why} className="mt-3 font-normal" />
              </div>
            ))}
          </div>
        </Section>
        <Section id="best" title="Best practices" h2={h2}>
          <ul className="flex flex-col gap-2">{L.best.map((b, i) => <li key={i} className="flex gap-2 font-normal"><Icon name="check" size={20} strokeWidth={2.6} className="mt-0.5 shrink-0 text-green" /><span>{inline(b)}</span></li>)}</ul>
        </Section>
        <Section id="summary" title="Summary" h2={h2}>
          <div className="rounded-xl bg-yellow-soft p-5"><ul className="flex list-disc flex-col gap-1.5 pl-5 font-normal marker:text-yellow-ink">{L.summary.map((s, i) => <li key={i}>{inline(s)}</li>)}</ul></div>
        </Section>
      </article>
    </>
  );
}

function Section({ id, title, h2, children }) {
  return <section id={id} aria-labelledby={`${id}-h`} className="scroll-mt-16"><h2 id={`${id}-h`} className={`${h2} mb-3`}>{title}</h2>{children}</section>;
}

function Example({ n, e, onOpen }) {
  const [out, setOut] = useState(null);
  const [notes, setNotes] = useState(true);
  const hasInput = e.stdin != null;
  const [typed, setTyped] = useState((e.stdin || "").replace(/\n$/, ""));
  function run() {
    let text = "";
    setOut({ text: "Starting Python…", busy: true });
    runPython(e.code, [], (ev) => {
      if (ev.type === "status") setOut({ text: ev.text, busy: true });
      if (ev.type === "out" || ev.type === "err" || ev.type === "error") text += ev.text;
      if (ev.type === "done" || ev.type === "error") setOut({ text: text.replace(/\n$/, "") || "(nothing printed)", error: ev.type === "error" });
    }, "", false, hasInput ? typed + "\n" : "");
  }
  const codeLines = e.code.trimEnd().split("\n").filter((l) => l.trim());
  return (
    <div className="card">
      <div className="mb-3 flex flex-wrap items-center gap-2">
        <span className="grid size-8 place-items-center rounded-full bg-blue-soft text-sm text-blue-ink">{n}</span>
        <h3 className="flex-1 text-lg font-bold">{e.title}</h3>
        <button className="btn btn-white min-h-10 px-4 text-sm" onClick={run} disabled={out?.busy}><Icon name="play" size={16} /> {out?.busy ? "Running…" : "Run it"}</button>
        <button className="btn btn-ghost min-h-10 px-3 text-sm" onClick={() => onOpen(e)}><Icon name="code" size={16} /> Open in the editor</button>
      </div>
      <CodeView code={e.code.trimEnd()} numbers />
      {hasInput && (
        <label className="mt-3 block">
          <span className="eyebrow mb-1 block">Typed input (one answer per line)</span>
          <textarea className="field w-full font-mono text-sm" rows={Math.max(2, typed.split("\n").length)}
            value={typed} onChange={(ev) => setTyped(ev.target.value)} spellCheck={false} />
          <span className="text-sm font-normal text-mute">The expected output uses the answers given here first. Change them and run again.</span>
        </label>
      )}
      <div className="mt-3 grid grid-cols-1 gap-3 md:grid-cols-2">
        <div>
          <p className="eyebrow mb-1">Expected output{e.varies ? " (varies by computer)" : ""}</p>
          <pre className="overflow-x-auto rounded-xl bg-page p-3 font-mono text-[13px] whitespace-pre-wrap">{e.output || "(nothing printed)"}</pre>
        </div>
        {out && (
          <div aria-live="polite">
            <p className="eyebrow mb-1">Your run (in the browser)</p>
            <pre className={`overflow-x-auto rounded-xl p-3 font-mono text-[13px] whitespace-pre-wrap ${out.error ? "bg-red-soft text-red-ink" : "bg-green-soft"}`}>{out.text}</pre>
          </div>
        )}
      </div>
      <button className="min-h-8 mt-3 text-sm font-semibold text-blue-ink hover:underline" aria-expanded={notes} onClick={() => setNotes(!notes)}>
        {notes ? "Hide" : "Show"} the line-by-line explanation
      </button>
      {notes && (
        <ol className="mt-2 flex flex-col gap-1.5">
          {codeLines.map((line, i) => (
            <li key={i} className="grid grid-cols-1 gap-1 rounded-lg bg-page p-2 sm:grid-cols-[minmax(0,2fr)_minmax(0,3fr)] sm:gap-3">
              <code className="overflow-x-auto font-mono text-[13px] font-normal whitespace-pre">{line.trim()}</code>
              <span className="text-[15px] font-normal">{inline(e.lines[i] || "")}</span>
            </li>
          ))}
        </ol>
      )}
      {e.note && <Rich text={e.note} className="mt-3 rounded-xl bg-yellow-soft p-3 text-[15px] font-normal" />}
    </div>
  );
}

function Comparison({ c }) {
  return (
    <div>
      <h3 className="text-lg font-bold">{c.title}</h3>
      {c.intro && <Rich text={c.intro} className="mt-1 mb-3 font-normal text-mute" />}
      <div className="overflow-x-auto rounded-xl border border-line bg-card">
        <table className="w-full min-w-[520px] text-left text-[15px]">
          <thead className="bg-page"><tr>{c.columns.map((h) => <th key={h} scope="col" className="px-3 py-2 font-bold">{inline(h)}</th>)}</tr></thead>
          <tbody>
            {c.rows.map((r, i) => (
              <tr key={i} className="border-t border-line align-top">
                {r.map((cell, j) => j === 0 ? <th key={j} scope="row" className="px-3 py-2 font-semibold">{inline(cell)}</th> : <td key={j} className="px-3 py-2 font-normal">{inline(cell)}</td>)}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
