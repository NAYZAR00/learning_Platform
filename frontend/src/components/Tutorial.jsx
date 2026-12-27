import { useEffect, useState } from "react";
import { Link } from "../router.jsx";
import CodeRunner from "./CodeRunner.jsx";
import { Icon } from "../academy/icons.jsx";
import { Crumbs } from "../academy/kit.jsx";
import TopBar from "./TopBar.jsx";
import { CodeView } from "../academy/code.jsx";
import { Lesson } from "./Stage.jsx";

import { Rich } from "./Rich.jsx";
import { EnglishNote } from "../i18n/ui.jsx";
import { tr } from "../i18n/index.js";

export { Rich };

// Every page in reading order: each stage's topics, then its practical lesson.
function pageList(stages) {
  return stages.flatMap((s) => [
    ...s.topics.map((t, i) => ({ stage: s, page: String(i), title: t.title })),
    { stage: s, page: "lesson", title: "Practical lesson" },
  ]);
}

const href = (p) => `/learn/${p.stage.id}/${p.page}`;

export default function Tutorial({ roadmap, done, path, onToggle, stats }) {
  const [, , stageId, pageId = "0"] = path.split("/");
  const pages = pageList(roadmap.stages);
  let at = pages.findIndex((p) => p.stage.id === stageId && p.page === pageId);
  if (at < 0) at = 0;
  const cur = pages[at], stage = cur.stage;
  const prev = pages[at - 1], next = pages[at + 1];
  const [menu, setMenu] = useState(false);

  useEffect(() => {
    setMenu(false);
    document.title = `${tr(cur.title)} · ${tr(stage.name)}`;
    return () => { document.title = "Python Academy"; };
  }, [path]); // eslint-disable-line react-hooks/exhaustive-deps

  const isLesson = cur.page === "lesson";
  const key = `${stage.id}-${isLesson ? "L" : cur.page}`;
  const keys = [...stage.topics.map((_, i) => `${stage.id}-${i}`), `${stage.id}-L`];
  const count = keys.filter((k) => done[k]).length;

  const item = (page, title, ok, mark) => (
    <li key={page}>
      <Link to={`/learn/${stage.id}/${page}`} className={cur.page === page ? "on" : ""} aria-current={cur.page === page ? "page" : undefined}>
        <span className={`tnum${ok ? " ok" : ""}`}>{ok ? <span role="img" aria-label="Done">✓</span> : mark}</span>
        <span>{title}</span>
      </Link>
    </li>
  );

  return (
    <div className="tut">
      <TopBar active="learn">
        <button type="button" className="menubtn" aria-expanded={menu} onClick={() => setMenu(!menu)}>
          {menu ? "Hide topics" : "Topics"}
        </button>
      </TopBar>

      <div className="twrap">
        <nav className="stabs" aria-label="Tutorials">
          {roadmap.stages.map((s) => (
            <Link key={s.id} to={`/learn/${s.id}/0`} className={s.id === stage.id ? "on" : ""} aria-current={s.id === stage.id ? "true" : undefined}>{s.name}</Link>
          ))}
        </nav>

        <div className={`tgrid${isLesson ? "" : " toc"}`}>
          <aside className={`tside${menu ? " open" : ""}`} aria-label={`Pages: ${stage.name}`}>
            <h2>{stage.name}</h2>
            <div className="tprog">
              {count} of {keys.length} done
              <i aria-hidden="true"><b style={{ width: `${(count / keys.length) * 100}%` }} /></i>
            </div>
            <ul>{stage.topics.map((t, i) => item(String(i), t.title, !!done[`${stage.id}-${i}`], i + 1))}</ul>
            <h3>Practice</h3>
            <ul>{item("lesson", stage.lesson.title, !!done[`${stage.id}-L`], <Icon name="code" size={15} />)}</ul>
          </aside>

          <div className="tmain">
            <Crumbs items={[["/roadmap", "AI roadmap"], [`/learn/${stage.id}/0`, stage.name], [null, cur.title]]} />
            {isLesson
              ? <Lesson key={path} full stage={stage} done={!!done[key]} onToggle={onToggle} />
              : <Page key={path} stage={stage} index={Number(cur.page)} />}
            <div className="pager">
              {prev ? <Link className="pbtn alt" to={href(prev)}>{prev.title}</Link> : <span />}
              {!isLesson && (
                <button type="button" className={`markbtn${done[key] ? " is" : ""}`} aria-pressed={!!done[key]} onClick={() => onToggle(key, !done[key])}>
                  {done[key] ? "Done" : "Mark as done"}
                </button>
              )}
              {next ? <Link className="pbtn" to={href(next)}>Next: {next.title}</Link> : <Link className="pbtn" to="/roadmap">Finish</Link>}
            </div>
          </div>

          {!isLesson && <OnThisPage topic={stage.topics[Number(cur.page)]} />}
        </div>
      </div>
    </div>
  );
}

const slug = (text) => "s-" + text.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");

// Links to the headings, in the order that Page shows them.
function OnThisPage({ topic: t }) {
  const heads = (t.sections || []).map((s) => s.heading);
  const items = [...heads.slice(0, 1), "Example", ...heads.slice(1)];
  if (t.points?.length || t.mistakes?.length) items.push("Key points");
  items.push("Test yourself");
  return (
    <nav className="trail" aria-labelledby="trail-title">
      <h2 id="trail-title">On this page</h2>
      {items.map((h) => <a key={h} href={`#${slug(h)}`}>{h}</a>)}
    </nav>
  );
}

function Section({ s }) {
  return (
    <section className="tsec" id={slug(s.heading)}>
      <h2>{s.heading}</h2>
      {s.body.map((p, i) => <p key={i} className="tpara"><Rich text={p} /></p>)}
    </section>
  );
}

export function List({ cls, title, items }) {
  return (
    <div className={`tbox ${cls}`}>
      <h3>{title}</h3>
      <ul>{items.map((x) => <li key={x}><Rich text={x} /></li>)}</ul>
    </div>
  );
}

function Page({ stage, index }) {
  const t = stage.topics[index];
  const key = `${stage.id}-${index}`;
  return (
    <article>
      <h1>{t.title}</h1>
      <p className="tdetail">{t.detail}</p>
      <EnglishNote text={t.body[0]} className="mb-5" />
      {t.body.map((p, i) => <p key={i} className="tpara"><Rich text={p} /></p>)}
      {t.sections?.[0] && <Section s={t.sections[0]} />}
      <Example id={key} ex={t.example} />
      {t.note && <div className="tnote"><b>Note:</b> <Rich text={t.note} /></div>}
      {t.sections?.slice(1).map((s) => <Section key={s.heading} s={s} />)}
      {(t.points?.length > 0 || t.mistakes?.length > 0) && (
        <div className="tboxes" id={slug("Key points")}>
          {t.points?.length > 0 && <List cls="tpoints" title="Key points" items={t.points} />}
          {t.mistakes?.length > 0 && <List cls="tmistakes" title="Common mistakes" items={t.mistakes} />}
        </div>
      )}
      <Quiz quiz={t.quiz} />
    </article>
  );
}

function Example({ id, ex }) {
  const [tryIt, setTryIt] = useState(false);
  return (
    <div className="ex" id={slug("Example")}>
      <h2>Example</h2>
      {tryIt
        ? <CodeRunner id={id} initial={ex.code} packages={[]} autoRun />
        : ex.lang === "bash"
          ? <pre className="excode"><code>{ex.code}</code></pre>
          : <CodeView code={ex.code} />}
      {!tryIt && (ex.runnable
        ? <button type="button" className="trybtn" onClick={() => setTryIt(true)}>▶ Run this code</button>
        : <p className="exnote">
            {ex.lang === "bash" ? "Run these commands in your terminal." : "This example cannot run in the browser. Run it on your computer or in "}
            {ex.lang !== "bash" && <a href="https://colab.research.google.com/" target="_blank" rel="noopener noreferrer">Google Colab</a>}
            {ex.lang !== "bash" && "."}
          </p>)}
    </div>
  );
}

function Quiz({ quiz }) {
  const [pick, setPick] = useState(null);
  const [checked, setChecked] = useState(false);
  const right = pick === quiz.answer;
  return (
    <div className="quiz" id={slug("Test yourself")}>
      <h2>Test yourself</h2>
      <p className="qq"><Rich text={quiz.question} /></p>
      <div role="radiogroup">
        {quiz.options.map((o, i) => (
          <label key={i} className={checked && i === quiz.answer ? "qright" : checked && i === pick ? "qwrong" : ""}>
            <input type="radio" name="quiz" checked={pick === i} onChange={() => { setPick(i); setChecked(false); }} />
            <span><Rich text={o} /></span>
          </label>
        ))}
      </div>
      <button type="button" className="trybtn" disabled={pick === null} onClick={() => setChecked(true)}>Check answer</button>
      {checked && <p className={`qfeed ${right ? "ok" : "no"}`} role="status">
        {right ? "Correct! " : "Not quite. "}<Rich text={quiz.why} />
      </p>}
    </div>
  );
}
