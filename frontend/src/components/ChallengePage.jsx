import { useEffect, useRef, useState } from "react";
import { api } from "../api.js";
import { addOutput, runPython } from "../python.js";
import { Link } from "../router.jsx";
import TopBar from "./TopBar.jsx";
import { LevelBadge } from "./Challenges.jsx";
import { Rich } from "./Rich.jsx";
import { tr } from "../i18n/index.js";
import { Confirm, Crumbs, ErrorState, Skeleton } from "../academy/kit.jsx";

// One challenge: instructions, an editor, sample tests and Attempt (all tests).
export default function ChallengePage({ cid, id, me, roadmap, onSolved }) {
  const [c, setC] = useState(null);
  const [error, setError] = useState("");
  const [tab, setTab] = useState("solve");

  useEffect(() => {
    setC(null); setTab("solve"); load();
  }, [cid]);
  function load() { setError(""); api.challenge(cid).then(setC).catch((e) => setError(e.message)); }

  useEffect(() => {
    if (c) document.title = `${tr(c.title)} · ${tr("Challenges")}`;
    return () => { document.title = "Python Academy"; };
  }, [c]);

  const solved = !!me.solved?.[cid];
  const stage = roadmap.stages.find((s) => s.id === c?.stage);

  return (
    <div className="chal">
      <TopBar active="challenges" />
      <div className="band cbody"><div className="wrap">
        <Crumbs items={[["/challenges", "Classic challenges"], [null, c?.title || cid]]} />
        {error && <ErrorState error={error} onRetry={load} back={["/challenges", "Back to the challenges"]} />}
        {!c && !error && <Skeleton>Loading the challenge…</Skeleton>}
        {c && <>
          <div className="ctitle">
            <div>
              <LevelBadge level={c.level} points={c.points} />
              <h1>{c.title}</h1>
              <p className="muted">{stage?.name}{solved && <>, <b className="ok">solved</b></>}</p>
            </div>
            <div className="ctabs" role="tablist">
              <button type="button" role="tab" aria-selected={tab === "solve"} onClick={() => setTab("solve")}>Solve</button>
              <button type="button" role="tab" aria-selected={tab === "solutions"} onClick={() => setTab("solutions")}>
                Solutions{solved ? "" : " (locked)"}
              </button>
            </div>
          </div>
          {tab === "solve"
            ? <Solve key={c.id} c={c} id={id} solved={solved} onSolved={(l) => { onSolved(l); }} onShow={() => setTab("solutions")} />
            : <Solutions c={c} id={id} solved={solved} />}
        </>}
      </div></div>
    </div>
  );
}

function Solve({ c, id, solved, onSolved, onShow }) {
  const KEY = `ai-roadmap-chal-${c.id}`;
  const [code, setCode] = useState(() => {
    try { return localStorage.getItem(KEY) ?? c.starter; } catch { return c.starter; }
  });
  const [mode, setMode] = useState("");     // "sample" or "attempt" while running
  const [status, setStatus] = useState("");
  const [out, setOut] = useState([]);       // printed output and errors
  const [results, setResults] = useState(null);
  const [ask, setAsk] = useState(false);    // "Reset code" pressed
  const [win, setWin] = useState(null);     // {points, rank} after a new solve
  const stop = useRef(null);

  useEffect(() => {
    try { code === c.starter ? localStorage.removeItem(KEY) : localStorage.setItem(KEY, code); } catch {}
  }, [code]); // eslint-disable-line react-hooks/exhaustive-deps

  const run = (which) => {
    setMode(which); setOut([]); setResults(null); setWin(null); setStatus("Starting…");
    let res = null;
    stop.current = runPython(code, [], async (ev) => {
      if (ev.type === "status") return setStatus(ev.text);
      if (ev.type === "results") { res = JSON.parse(ev.text); return setResults(res); }
      if (ev.type === "out" || ev.type === "err" || ev.type === "img") return setOut((o) => addOutput(o, ev));
      if (ev.type === "error") {
        setMode(""); setStatus("");
        return setOut((o) => [...o, { type: "err", text: ev.text }]);
      }
      if (ev.type === "done") {
        setStatus("");
        if (which === "attempt" && res?.length && res.every((r) => r.ok)) {
          try {
            const firstTime = !solved;
            const l = await api.solve(id, c.id, code);
            onSolved(l);
            setWin({ firstTime, points: l.points, rank: l.rank });
          } catch (e) {
            setOut((o) => [...o, { type: "err", text: `Passed, but not saved: ${e.message}` }]);
          }
        }
        setMode("");
      }
    }, c.tests, which === "sample");
  };

  const onKey = (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key === "Enter") { e.preventDefault(); if (!mode) run("sample"); return; }
    if (e.key !== "Tab" || e.shiftKey) return;
    e.preventDefault();
    const el = e.target, s = el.selectionStart;
    setCode(code.slice(0, s) + "    " + code.slice(el.selectionEnd));
    requestAnimationFrame(() => { el.selectionStart = el.selectionEnd = s + 4; });
  };

  const passed = results?.filter((r) => r.ok).length ?? 0;
  const lines = code.split("\n").length;

  return (
    <div className="solve">
      {ask && <Confirm title="Reset your code?" stay="Keep my code" go="Reset code" onStay={() => setAsk(false)} onGo={() => { setCode(c.starter); setAsk(false); }}>Your changes will be replaced by the starter code.</Confirm>}
      <section className="cdesc">
        <h2>Instructions</h2>
        {c.description.map((p, i) => <p key={i}><Rich text={p} /></p>)}
        <h3>How it works</h3>
        <ul>
          <li><b>Sample tests</b> runs the tests you can see below.</li>
          <li><b>Attempt</b> also runs hidden tests. Pass them all to solve the challenge and earn {c.points} points.</li>
          <li>Your code runs in your browser and is saved on this device as you type.</li>
        </ul>
        <details className="samples">
          <summary>Show the sample tests</summary>
          <pre>{c.tests.split("\n").filter((l) => !l.includes("hidden=True")).join("\n").trim()}</pre>
        </details>
      </section>

      <section className="cwork">
        <div className="code">
          <div className="cbar">
            <span>Your solution</span>
            <div className="cbtns">
              {code !== c.starter && !mode && <button type="button" className="ghost" onClick={() => setAsk(true)}>Reset code</button>}
              {mode
                ? <button type="button" className="copy" onClick={() => stop.current?.()}>Stop</button>
                : <>
                  <button type="button" className="ghost" onClick={() => run("sample")}>Sample tests</button>
                  <button type="button" className="copy" onClick={() => run("attempt")}>Attempt</button>
                </>}
            </div>
          </div>
          <textarea className="editor" spellCheck="false" aria-label="Your solution" value={code}
            rows={Math.min(Math.max(lines + 2, 12), 30)} onChange={(e) => setCode(e.target.value)} onKeyDown={onKey} />
        </div>

        <div className="results" aria-live="polite">
          {status && <p className="ostatus">{status}</p>}
          {win && (
            <div className="win">
              <b>{win.firstTime ? `Solved! +${c.points} points.` : "Solved again. Your shared solution was updated."}</b>
              <span>You now have {win.points} points. Your rank: {win.rank}.</span>
              <button type="button" className="btn" onClick={onShow}>See other solutions</button>
            </div>
          )}
          {results && (
            <>
              <p className={`tsum ${passed === results.length ? "pass" : "fail"}`}>
                {passed} of {results.length} {mode === "sample" || results.every((r) => !r.hidden) ? "sample " : ""}tests passed
              </p>
              <ul className="tests">
                {results.map((r, i) => (
                  <li key={i} className={r.ok ? "pass" : "fail"}>
                    <span>{r.ok ? "✓" : "✗"}</span>
                    <div><b>{r.name}</b>{r.msg && <small>{r.msg}</small>}</div>
                  </li>
                ))}
              </ul>
            </>
          )}
          {out.length > 0 && (
            <div className="output">
              {out.map((o, i) => o.type === "img"
                ? <img key={i} src={`data:image/png;base64,${o.text}`} alt="Chart made by the code" />
                : <pre key={i} className={o.type === "out" ? "" : "oerr"}>{o.text}</pre>)}
            </div>
          )}
          {!status && !results && !out.length && <p className="muted">Results appear here.</p>}
        </div>
      </section>
    </div>
  );
}

function Solutions({ c, id, solved }) {
  const [list, setList] = useState(null);
  const [error, setError] = useState("");

  const load = () => api.solutions(c.id, id).then(setList).catch((e) => setError(e.message));
  useEffect(() => { if (solved) load(); }, [solved, c.id]); // eslint-disable-line react-hooks/exhaustive-deps

  if (!solved) {
    return (
      <div className="locked">
        <h2>Solve it first</h2>
        <p>Other learners' solutions unlock once you pass every test. Comparing your code with theirs is one of the best ways to learn, so it's worth the effort.</p>
      </div>
    );
  }

  const vote = async (s) => {
    const up = !s.votedByMe;
    setList((l) => l.map((x) => x.id === s.id ? { ...x, votedByMe: up, votes: x.votes + (up ? 1 : -1) } : x));
    try { await api.vote(c.id, s.id, id, up); } catch (e) { setError(e.message); load(); }
  };

  return (
    <div className="sols">
      <p className="muted">Sorted by votes. Vote for solutions that are clear and clever.</p>
      {error && <p className="cerr">{error}</p>}
      {!list && !error && <p className="muted">Loading…</p>}
      {list?.map((s) => (
        <article key={s.id} className={`sol ${s.mine ? "mine" : ""}`}>
          <header>
            <b>{s.nickname}{s.mine ? " (you)" : ""}</b>
            {s.mine
              ? <span className="votes">{s.votes} {s.votes === 1 ? "vote" : "votes"}</span>
              : <button type="button" className={`votebtn ${s.votedByMe ? "on" : ""}`} aria-pressed={s.votedByMe} onClick={() => vote(s)}>
                ▲ {s.votes} {s.votes === 1 ? "vote" : "votes"}
              </button>}
          </header>
          <pre>{s.code}</pre>
        </article>
      ))}
    </div>
  );
}
