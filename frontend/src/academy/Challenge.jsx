import { lazy, Suspense, useEffect, useState } from "react";
import { api, askCoach } from "../api.js";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { Mascot } from "./brand.jsx";
import { CodeView, HighlightEditor, Rich } from "./code.jsx";
import { ChatPanel } from "./Tutor.jsx";
import { Confirm, Crumbs, EmptyState, ErrorState, Notice, Skeleton, toast } from "./kit.jsx";
import { BadgeIcon } from "./ui.jsx";
import { useAnnounced } from "./seen.js";
import { useChallenge } from "./useChallenge.js";
import { DifficultyBadge, StatusIcon, ago, duration } from "./Practice.jsx";
import { missingUnits } from "./Projects.jsx";
import { EnglishNote } from "../i18n/ui.jsx";

// The reward notice comes with styles and pictures of its own.
const XPNotification = lazy(() => import("../practice/notice"));

export const COACH_IDEAS = ["Explain the problem", "Give me a hint", "Review my code", "Find the logical error",
  "What's the time and space complexity?", "Suggest a better solution", "Give me a similar problem"];

export default function Challenge({ id, cid, me, units, setMe }) {
  const [tab, setTab] = useState(() => (location.hash === "#history" ? "history" : "problem"));
  const [history, setHistory] = useState(null);
  const [coach, setCoach] = useState(false);
  const [confirmReset, setConfirmReset] = useState(false);
  const loadHistory = () => api.practiceSubmissions(id, cid).then((d) => setHistory(d.submissions)).catch(() => {});
  const { data, error, load, code, setCode, reset, hints, setHints, busy, run, result, resultRef, reward, setReward } =
    useChallenge(id, cid, setMe, () => { if (tab === "history") loadHistory(); });
  useEffect(() => { if (tab === "history") loadHistory(); }, [tab]);

  // A notification about a review leads to the submissions, also when this page is open.
  useEffect(() => {
    const show = () => { if (location.hash === "#history") { setTab("history"); loadHistory(); } };
    addEventListener("popstate", show);
    return () => removeEventListener("popstate", show);
  }, [id, cid]);

  if (error) {
    const home = cid.startsWith("pj-") ? ["/projects", "Back to the projects"] : ["/practice", "See all missions"];
    const back = <Link to={home[0]} className="btn btn-primary">{home[1]}</Link>;
    if (error.status === 404) return <div className="card"><EmptyState as="h1" mood="wow" title="There's no challenge with that name" action={back} /></div>;
    const need = error.data?.mission?.needs;
    if (need) return <div className="card"><EmptyState as="h1" mood="sleepy" title="This mission is locked" action={<Link to={`/practice?topic=${need.id}`} className="btn btn-primary">Go to {need.title}</Link>}>{error.message}</EmptyState></div>;
    if (error.status === 403) return <div className="card"><EmptyState as="h1" mood="sleepy" title="Still locked" action={<Link to="/course" className="btn btn-primary">Back to the course</Link>}>{error.message}</EmptyState></div>;
    return <ErrorState title="The challenge didn't load" error={error.message} onRetry={load} back={home} />;
  }
  if (!data) return <Skeleton>Loading the challenge…</Skeleton>;
  const c = data.challenge;
  const solved = data.status?.status === "solved";
  const idx = data.siblings.findIndex((s) => s.id === c.id);
  const next = data.siblings[idx + 1];
  const course = data.course; // set for Python course tasks
  const real = c.id.startsWith("pj-"); // a real-world project
  const base = course ? "/course/task/" : real ? "/projects/" : "/practice/c/";
  const first = real && !solved ? missingUnits(c.project.needs, units, me) : [];
  const hintList = c.hints || [];
  const noPip = c.kind === "test";

  return (
    <>
      <Crumbs className="mb-3" items={course
        ? [["/course", "Python course"], [`/course/m/${course.module}`, `Module ${course.moduleNumber}`], [course.lesson ? `/course/lesson/${course.lesson}#practice` : null, data.categoryTitle]]
        : real ? [["/projects", "Projects"], [null, c.title]]
        : [["/practice", "Practice Missions"], [`/practice?topic=${c.category}`, data.categoryTitle], [null, c.title]]} />
      <header className="mb-5 flex flex-wrap items-center gap-3">
        {data.status && <StatusIcon status={data.status.status} size={28} />}
        <h1 className="text-2xl sm:text-3xl">{c.title}</h1>
        <DifficultyBadge d={c.difficulty} />
        <span className="text-mute">{data.kindTitle}</span>
        {c.xp > 0 && <span className="text-yellow-ink">+{c.xp} XP</span>}
      </header>
      {first.length > 0 && <Notice className="mb-4">This project builds on units you haven't finished: {first.map((u, i) => <span key={u.id}>{i > 0 && ", "}<Link to={`/path#${u.id}`} className="link">{u.title}</Link></span>)}. You can still try it now.</Notice>}
      {noPip && <Notice tone="orange" className="mb-4">Practical test: no hints and no Pip. Your score is the share of tests your best submission passes; the module needs 80% across the three programs.</Notice>}

      <div className="grid items-start gap-5 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.15fr)]">
        {/* ---------- Problem, hints, submissions ---------- */}
        <section className="card min-w-0 p-0" aria-label="Challenge">
          <div className="flex border-b border-line px-3 pt-2" role="tablist" aria-label="Challenge sections">
            {[["problem", c.project ? "Project" : "Problem"], ...(hintList.length ? [["hints", `Hints (${Math.min(hints, hintList.length)}/${hintList.length})`]] : []), ["history", "Submissions"]].map(([k, label]) => (
              <button key={k} role="tab" aria-selected={tab === k} aria-controls={`panel-${k}`} id={`tab-${k}`} onClick={() => setTab(k)}
                className={`-mb-px border-b-[3px] px-3 py-3 ${tab === k ? "border-primary font-semibold text-blue-ink" : "border-transparent text-mute hover:text-ink"}`}>
                {label}
              </button>
            ))}
          </div>
          <div className="max-h-none p-5 lg:max-h-[calc(100dvh-240px)] lg:overflow-y-auto" role="tabpanel" id={`panel-${tab}`} aria-labelledby={`tab-${tab}`}>
            {tab === "problem" && <Problem c={c} />}
            {tab === "hints" && <Hints list={hintList} open={hints} onOpen={setHints} onCoach={() => setCoach(true)} />}
            {tab === "history" && <History list={history} onLoad={(s) => { setCode(s.code); setTab("problem"); }} />}
          </div>
        </section>

        {/* ---------- Editor and results ---------- */}
        <section className="flex min-w-0 flex-col gap-3" aria-label="Your solution">
          <div className="flex flex-wrap items-center gap-2">
            <span className="mr-auto font-mono text-sm font-medium text-mute">solution.py</span>
            <button className="btn btn-ghost min-h-10 px-3" onClick={() => setConfirmReset(true)}>Reset code</button>
            {!noPip && <button className="btn btn-white min-h-10 px-3" onClick={() => setCoach(true)} aria-haspopup="dialog"><Mascot size={24} /> Ask Pip</button>}
          </div>
          <HighlightEditor value={code} onChange={setCode} onRun={() => run(false)} onSubmit={() => run(true)} label={`Code for ${c.title}`} />
          <div className="flex flex-wrap items-center gap-2">
            <button className="btn btn-white" onClick={() => run(false)} disabled={!!busy || !data.runner}>
              <Icon name="play" size={18} /> {busy === "run" ? "Running…" : "Run code"}
            </button>
            <button className="btn btn-primary" onClick={() => run(true)} disabled={!!busy || !data.runner}>
              {busy === "submit" ? "Checking…" : "Submit solution"}
            </button>
            <span className="text-sm text-mute">Ctrl or ⌘ + Enter runs your code. Add Shift to submit.</span>
          </div>
          {!data.runner && <Notice tone="orange" role="alert">Code can't run right now: the code runner is offline on this server. Your code is saved in this browser.</Notice>}
          <div ref={resultRef} aria-live="polite">
            {busy && <Running submit={busy === "submit"} />}
            {!busy && result && <Result r={result} c={c} next={next} base={base} course={course} />}
          </div>
        </section>
      </div>

      {reward?.me && <Suspense fallback={null}><XPNotification reward={reward} onClose={() => setReward(null)} /></Suspense>}
      {confirmReset && (
        <Confirm title="Reset your code?" stay="Keep my code" go="Reset code" onStay={() => setConfirmReset(false)}
          onGo={() => { reset(); setConfirmReset(false); toast("Code reset"); }}>Your changes will be replaced by the starter code.</Confirm>
      )}
      {coach && !noPip && (
        <ChatPanel id={id} topic={cid} ideas={COACH_IDEAS} onClose={() => setCoach(false)}
          title="Ask Pip" subtitle={solved ? "You solved it, so full solutions are OK" : "Hints, not answers"}
          greeting={solved
            ? "Nice work solving it! I can review your code, explain its complexity, or show a cleaner version."
            : "Hi! I'm Pip. I've read the challenge and your code. I won't write it for you, but I'll help you get there."}
          placeholder="Ask about this challenge or your code…"
          ask={(messages, onEvent, signal) => askCoach(id, cid, { code, messages }, onEvent, signal)} />
      )}
    </>
  );
}

// Hints from small to big, one at a time.
export function Hints({ list, open, onOpen, onCoach }) {
  return (
    <div className="flex flex-col gap-3">
      <p className="font-normal text-mute">Hints get more specific as you go. Try each one before opening the next.</p>
      {list.slice(0, open).map((h, i) => (
        <div key={i} className="rounded-xl bg-yellow-soft p-4">
          <div className="eyebrow mb-1 text-yellow-ink">Hint {i + 1}</div>
          <Rich text={h} className="font-normal" />
        </div>
      ))}
      {open < list.length && (
        <button className="btn btn-white self-start" onClick={() => onOpen(open + 1)}>
          <Icon name="sparkle" size={20} /> Show hint {open + 1} of {list.length}
        </button>
      )}
      <button className="btn btn-ghost self-start" onClick={onCoach}><Mascot size={26} /> Still stuck? Ask Pip</button>
    </div>
  );
}

export function Problem({ c }) {
  const h = "mb-2 mt-6 text-[17px]";
  const p = c.project;
  const list = (items, marker) => <ul className={`flex list-disc flex-col gap-1.5 pl-5 ${marker}`}>{items.map((r, i) => <li key={i}><Rich text={r} /></li>)}</ul>;
  return (
    <div className="font-normal leading-relaxed">
      <EnglishNote text={c.description} className="mb-4" />
      <Rich text={c.description} className="text-[16px]" />
      {c.stdin && <p className="mt-3 rounded-xl bg-blue-soft p-3 text-sm text-blue-ink">This program reads input. When it runs, <code className="font-mono">input()</code> receives the lines shown under Input below, one per call. Each typed answer appears in the output right after its prompt, as in a terminal. Submitting also runs hidden tests with other answers.</p>}
      {p && (
        <>
          <h2 className={h}>Objectives</h2>{list(p.objectives, "marker:text-blue")}
          <h2 className={h}>Features</h2>{list(p.features, "marker:text-green")}
          <h2 className={h}>Step-by-step implementation</h2>
          <ol className="flex list-decimal flex-col gap-1.5 pl-5 marker:font-bold marker:text-blue">{p.steps.map((r, i) => <li key={i}><Rich text={r} /></li>)}</ol>
          <h2 className={h}>Expected output</h2><CodeView code={p.expected} className="!p-3 text-[13px]" />
          <h2 className={h}>Testing requirements</h2>{list(p.testing, "marker:text-orange")}
          <h2 className={h}>Final assessment</h2>{list(p.assessment, "marker:text-yellow")}
        </>
      )}
      {c.requirements?.length > 0 && <><h2 className={h}>Requirements</h2>
      <ul className="flex list-disc flex-col gap-1.5 pl-5 marker:text-green">{c.requirements.map((r, i) => <li key={i}><Rich text={r} /></li>)}</ul></>}
      {c.examples?.length > 0 && <><h2 className={h}>Examples</h2>
      <div className="flex flex-col gap-3">
        {c.examples.map((e, i) => (
          <div key={i} className="rounded-xl border border-line p-3">
            <div className="eyebrow mb-1">Input</div>
            <CodeView code={e.input} className="!p-3 text-[13px]" />
            <div className="eyebrow mt-2 mb-1">Output</div>
            <CodeView code={e.output} className="!p-3 text-[13px]" />
            {e.explain && <p className="mt-2 text-sm text-mute">{e.explain}</p>}
          </div>
        ))}
      </div></>}
      {c.constraints?.length > 0 && <><h2 className={h}>Constraints</h2>
      <ul className="flex list-disc flex-col gap-1.5 pl-5 marker:text-orange">{c.constraints.map((r, i) => <li key={i}><Rich text={r} /></li>)}</ul></>}
      <h2 className={h}>Sample tests</h2>
      {c.setup && (<><p className="mb-1 text-sm text-mute">The tests first run this setup:</p><CodeView code={c.setup.trimEnd()} className="mb-3 !p-3 text-[13px]" /></>)}
      <ul className="flex flex-col gap-2">
        {c.sampleTests.map((t, i) => (
          <li key={i} className="rounded-xl bg-page p-3">
            <div className="text-sm font-semibold">{t.name}</div>
            <code className="mt-1 block font-mono text-[13px] break-all text-ink">
              {t.call} {t.raises ? <span className="text-red-ink">raises {t.raises}</span> : <span className="text-green-ink"><span className="text-mute">gives </span>{t.expected}</span>}
            </code>
            {t.maxMs && <div className="mt-1 text-xs font-medium text-orange-ink">Must finish in under {t.maxMs} ms</div>}
          </li>
        ))}
      </ul>
      <p className="mt-3 text-sm text-mute">
        <Icon name="lock" size={16} className="mr-1 inline align-[-3px]" />
        Plus {c.hiddenCount} hidden test{c.hiddenCount === 1 ? "" : "s"} when you submit. Code runs with a {c.timeLimit}-second limit.
      </p>
    </div>
  );
}

export function Running({ submit }) {
  return (
    <div className="card flex items-center gap-3" role="status">
      <span className="size-5 animate-spin rounded-full border-[3px] border-blue border-t-transparent" aria-hidden="true" />
      <span className="font-semibold">{submit ? "Running every test in the sandbox…" : "Running the sample tests in the sandbox…"}</span>
    </div>
  );
}

function verdict(r) {
  const e = r.result.error;
  if (e.startsWith("Time limit")) return ["Time limit exceeded", "red"];
  if (e.startsWith("Memory limit")) return ["Memory limit exceeded", "red"];
  if (e.startsWith("SyntaxError") || e.startsWith("IndentationError")) return ["Syntax error", "red"];
  if (e) return ["Runtime error", "red"];
  if (r.ok) return r.mode === "submit" ? ["Accepted", "green"] : ["Sample tests passed", "green"];
  if (r.result.results.some((t) => !t.ok && t.msg.includes("too slow"))) return ["Too slow", "orange"];
  return [r.mode === "submit" ? "Wrong answer" : "Some sample tests failed", "red"];
}

export function Result({ r, c, next, base, course }) {
  if (r.failed) return <Notice tone="red" role="alert">{r.failed}</Notice>;
  const [title, color] = verdict(r);
  const tone = { green: "border-green bg-green-soft text-green-ink", red: "border-red bg-red-soft text-red-ink", orange: "border-orange bg-orange-soft text-orange-ink" }[color];
  const res = r.result;
  return (
    <div className="flex flex-col gap-3">
      {r.course?.moduleCompleted && (
        <div className="card flex flex-wrap items-center gap-3 border-yellow bg-yellow-soft">
          <Icon name="medal" size={36} className="text-yellow" />
          <p className="flex-1 text-lg font-bold text-yellow-ink">Module complete! +50 XP</p>
          <Link to={`/course/certificate/${r.course.module}`} className="btn btn-white">See your certificate</Link>
        </div>
      )}
      {r.course?.testPassed && <p className="card border-green bg-green-soft font-bold text-green-ink">Practical test passed! +30 XP</p>}
      {r.practice?.solvedNow && <Solved r={r} c={c} next={next} base={base} course={course} real={base === "/projects/"} />}
      <div className="card p-0">
        <div className={`flex flex-wrap items-center gap-x-4 gap-y-1 rounded-t-2xl border-b px-5 py-3 ${tone}`}>
          <span className="text-lg font-bold">{title}</span>
          <span className="font-semibold">{r.passed}/{r.total} {r.mode === "submit" ? "tests" : "sample tests"} passed</span>
          {r.practice?.personalBest && !r.practice.solvedNow && <span className="chip bg-yellow-soft py-0.5 text-xs text-yellow-ink">New personal best</span>}
        </div>
        <div className="flex flex-col gap-3 p-5">
          <p className="text-sm font-medium text-mute">
            Execution time: <span className="text-ink">{res.ms.toFixed(1)} ms</span> (your code {res.code_ms.toFixed(1)} ms, the rest is tests)
          </p>
          {res.error && <pre className="overflow-x-auto rounded-xl bg-red-soft p-3 font-mono text-[13px] whitespace-pre-wrap text-red-ink" role="alert">{res.error}</pre>}
          {res.results.length > 0 && (
            <ul className="flex flex-col gap-1.5" aria-label="Test results">
              {res.results.map((t, i) => (
                <li key={i} className={`flex items-start gap-2.5 rounded-lg px-3 py-2 ${t.ok ? "bg-green-soft/60" : "bg-red-soft/70"}`}>
                  <Icon name={t.ok ? "check" : "x"} size={18} strokeWidth={2.6} className={`mt-0.5 shrink-0 ${t.ok ? "text-green-ink" : "text-red-ink"}`} />
                  <div className="min-w-0 flex-1">
                    <div className="flex justify-between gap-2 font-semibold">
                      <span className="flex items-center gap-1.5">{t.hidden && <Icon name="lock" size={14} className="text-mute" />}{t.name}</span>
                      <span className="shrink-0 font-mono text-xs font-medium text-mute">{t.ms.toFixed(1)} ms</span>
                    </div>
                    {t.msg && <div className="font-mono text-[13px] break-words text-red-ink">{t.msg}</div>}
                  </div>
                </li>
              ))}
            </ul>
          )}
          {res.output && (
            <div>
              <div className="eyebrow mb-1">Printed output</div>
              <pre className="max-h-60 overflow-auto rounded-xl bg-code p-3 font-mono text-[13px] whitespace-pre-wrap text-[#e8edf5]">{res.output}</pre>
            </div>
          )}
          {r.mode === "run" && r.ok && <p className="text-sm font-medium text-mute">Sample tests pass. Submit to run the hidden tests too.</p>}
        </div>
      </div>
    </div>
  );
}

function Solved({ r, c, next, base, course, real }) {
  const p = r.practice, e = r.earned || {};
  useAnnounced(r.earned);
  return (
    <div className="card flex flex-col gap-3 bg-green-soft">
      <div className="flex items-center gap-3">
        <Mascot size={64} mood="wow" />
        <div>
          <p className="text-xl font-bold text-green-ink">Solved! +{p.xp} XP</p>
          <p className="font-medium text-green-ink">Time to solve: {duration(p.solveSeconds)}{e.streak ? `, ${e.streak}-day streak` : ""}{e.levelUp ? ". Level up!" : ""}</p>
        </div>
      </div>
      {p.missions?.length > 0 && (
        <ul className="flex flex-col gap-1">
          {p.missions.map((m) => <li key={m.id} className="font-semibold"><Icon name="target" size={18} className="mr-1 inline text-red" /> Weekly mission done: {m.title} (+{m.xp} XP)</li>)}
        </ul>
      )}
      {r.mission && (
        <p className="font-medium">{r.mission.chest === "ready"
          ? <>Mission complete: {r.mission.title}. <Link to={`/practice?topic=${r.mission.id}`} className="link">Open your treasure chest</Link></>
          : <>{r.mission.title}: {r.mission.solved} of {r.mission.total} solved</>}</p>
      )}
      {e.badges?.length > 0 && (
        <ul className="flex flex-wrap gap-3">
          {e.badges.map((b) => <li key={b.id} className="flex items-center gap-2 rounded-xl bg-card px-3 py-2 font-semibold"><BadgeIcon badge={b} size={36} /> New badge: {b.title}</li>)}
        </ul>
      )}
      <div className="flex flex-wrap gap-2">
        {next ? <Link to={`${base}${next.id}`} className="btn btn-primary">Next: {next.title} <Icon name="chevron" size={20} strokeWidth={2.6} /></Link>
          : course ? <Link to={`/course/m/${course.module}`} className="btn btn-primary">Back to the module</Link>
          : <Link to={real ? "/projects" : "/practice"} className="btn btn-primary">{real ? "More projects" : "See all missions"}</Link>}
        {course
          ? course.lesson && <Link to={`/course/lesson/${course.lesson}#practice`} className="btn btn-white">Back to the lesson</Link>
          : <Link to="/practice/progress" className="btn btn-white">My progress</Link>}
      </div>
    </div>
  );
}

function History({ list, onLoad }) {
  const [open, setOpen] = useState(null);
  if (!list) return <p className="font-medium text-mute" role="status">Loading…</p>;
  if (!list.length) return <p className="font-normal text-mute">No runs yet. Your runs and submissions will appear here.</p>;
  return (
    <ul className="flex flex-col gap-2">
      <li className="text-[15px] text-mute">Instructors can read what you submit, and may leave feedback here.</li>
      {list.map((s) => (
        <li key={s.id} className="rounded-xl border border-line">
          <button className="flex w-full items-center gap-3 px-3 py-2.5 text-left" aria-expanded={open === s.id} onClick={() => setOpen(open === s.id ? null : s.id)}>
            <Icon name={s.ok ? "check" : "x"} size={20} strokeWidth={2.6} className={s.ok ? "text-green" : "text-red"} />
            <span className={`chip py-0.5 text-xs ${s.mode === "submit" ? "bg-blue-soft text-blue-ink" : "bg-page text-mute"}`}>{s.mode === "submit" ? "Submit" : "Run"}</span>
            <span className="flex-1 font-semibold">{s.error ? s.error.split(":")[0] : `${s.passed}/${s.total} passed`}</span>
            <span className="text-sm font-medium text-mute">{ago(s.at)}</span>
          </button>
          {s.review && (
            <div className={`mx-3 mb-3 rounded-lg p-3 ${s.review.verdict === "good" ? "bg-green-soft text-green-ink" : "bg-orange-soft text-orange-ink"}`}>
              <p className="flex items-center gap-2 font-semibold"><Icon name={s.review.verdict === "good" ? "check" : "alert"} size={18} /><span>{s.review.verdict === "good" ? "Reviewed: looks good" : "Reviewed: needs changes"}</span></p>
              {s.review.feedback && <p className="mt-1 whitespace-pre-wrap" translate="no">{s.review.feedback}</p>}
            </div>
          )}
          {open === s.id && (
            <div className="flex flex-col gap-2 border-t border-line p-3">
              {s.error && <pre className="rounded-lg bg-red-soft p-2 font-mono text-xs whitespace-pre-wrap text-red-ink">{s.error}</pre>}
              {s.results?.filter((t) => !t.ok).map((t, i) => <div key={i} className="font-mono text-xs text-red-ink">✗ {t.name}{t.msg && `: ${t.msg}`}</div>)}
              <CodeView code={s.code.trimEnd()} className="!p-3 text-[13px]" />
              <button className="btn btn-white min-h-10 self-start px-3 text-sm" onClick={() => onLoad(s)}>Load this code into the editor</button>
            </div>
          )}
        </li>
      ))}
    </ul>
  );
}
