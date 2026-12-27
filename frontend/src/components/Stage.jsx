import { useState } from "react";
import { frac } from "../progress.js";
import CodeRunner from "./CodeRunner.jsx";
import { Link } from "../router.jsx";
import { Rich } from "./Rich.jsx";
import { EnglishNote } from "../i18n/ui.jsx";
import { tr } from "../i18n/index.js";

export default function Stage({ stage: s, done, core, onToggle }) {
  const f = frac(s, done);
  return (
    <section className={`band stage${core ? "" : " opt"}`} id={s.id}><div className="wrap">
      <div className="shead">
        <div>
          <h2>{s.name}</h2>
          <div className="meta">
            <span className="chip">{core ? "Core for your track" : "Optional for your track"}</span>
            <span>About {s.hours} hours</span><span>{s.topics.length} topics</span>
          </div>
        </div>
        <div className="pct">{Math.round(f * 100)}%</div>
        <div className="pbar"><i style={{ width: `${f * 100}%` }} /></div>
      </div>

      <div className="cols">
        <div>
          <p className="why">{s.why}</p>
          <ul className="topics">
            {s.topics.map((t, i) => {
              const k = `${s.id}-${i}`;
              return (
                <li key={k}><label htmlFor={k}>
                  <input type="checkbox" id={k} checked={!!done[k]} onChange={(e) => onToggle(k, e.target.checked)} />
                  <span><b>{t.title}</b><small>{t.detail}</small></span>
                </label><Link className="read" to={`/learn/${s.id}/${i}`}>Tutorial</Link></li>
              );
            })}
          </ul>
        </div>
        <aside className="side">
          <h3>Learn from</h3>
          <ul className="res">
            {s.resources.map((r) => (
              <li key={r.url + r.title}><a href={r.url} target="_blank" rel="noopener noreferrer">{r.title}</a><span>{r.note}</span></li>
            ))}
          </ul>
          <div className="proj"><h3>Build this</h3><p>{s.project}</p></div>
        </aside>
      </div>

      <Lesson stage={s} done={!!done[`${s.id}-L`]} onToggle={onToggle} />
    </div></section>
  );
}

// The practical lesson. `full` (on its tutorial page) adds the goal, a
// walk-through of the code, the expected output and troubleshooting.
export function Lesson({ stage, done, onToggle, full }) {
  const H = full ? "h1" : "h3"; // it is the page title on its own page
  const l = stage.lesson, key = `${stage.id}-L`;
  const [copied, setCopied] = useState("Copy code");
  const copy = async () => {
    try { await navigator.clipboard.writeText(l.code); setCopied("Copied"); }
    catch { setCopied("Select the code to copy"); }
    setTimeout(() => setCopied("Copy code"), 2000);
  };
  return (
    <div className="lesson" id={`${stage.id}-lesson`}>
      <div className="lhead">
        <div>
          <p className="kick">Practical lesson, about {l.minutes} minutes</p>
          <H>{l.title}</H>
        </div>
        <label className="ldone" htmlFor={key}>
          <input type="checkbox" id={key} checked={done} onChange={(e) => onToggle(key, e.target.checked)} /> I finished this lesson
        </label>
      </div>
      {full && <EnglishNote text={l.goal || l.steps[0]} className="my-4" />}
      {full && l.goal && <p className="lgoal"><b>Goal:</b> <Rich text={l.goal} /></p>}
      <p className="setup"><b>Setup:</b> <code>{tr(l.setup)}</code></p>
      <div className="lcols">
        <ol className="steps">{l.steps.map((x) => <li key={x}>{x}</li>)}</ol>
        {l.runnable
          ? <CodeRunner id={stage.id} initial={l.code} packages={l.packages || []} />
          : <div className="code">
              <div className="cbar"><span>Run this on your computer</span><button type="button" className="copy" onClick={copy}>{copied}</button></div>
              <pre><code>{l.code}</code></pre>
              <p className="runnote">{l.runNote} <a href="https://colab.research.google.com/" target="_blank" rel="noopener noreferrer">Open Google Colab</a></p>
            </div>}
      </div>
      {full && l.explain?.length > 0 && (
        <section className="lexplain">
          <h3>How the code works</h3>
          <ol>{l.explain.map((x) => <li key={x}><Rich text={x} /></li>)}</ol>
        </section>
      )}
      {full && l.expected && <div className="lexpected"><b>What you should see:</b> <Rich text={l.expected} /></div>}
      {full && l.troubleshoot?.length > 0 && (
        <div className="tbox tmistakes">
          <h3>If something goes wrong</h3>
          <ul>{l.troubleshoot.map((x) => <li key={x}><Rich text={x} /></li>)}</ul>
        </div>
      )}
      <div className="next"><b>Try next</b><ul>{l.next.map((x) => <li key={x}>{x}</li>)}</ul></div>
      {!full && <p className="lmore"><Link to={`/learn/${stage.id}/lesson`}>Full walk-through: how the code works, what to expect, and fixes</Link></p>}
    </div>
  );
}
