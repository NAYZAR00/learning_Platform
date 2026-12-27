import { useEffect, useState } from "react";
import { api } from "../api.js";
import { Link, navigate } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { Mascot } from "./brand.jsx";
import { CodeView, Rich } from "./code.jsx";
import { Confirm } from "./kit.jsx";
import { BadgeIcon } from "./ui.jsx";
import { useAnnounced } from "./seen.js";
import { Exercise, TYPE_LABEL, initialValue, isAnswered, outputText, prepare, TypedInput } from "./Exercises.jsx";
import { tr } from "../i18n/index.js";

// The full-screen player for a module's exam, graded at the end. A lesson's
// quiz is part of its mission (src/mission/CourseMission.tsx).

const reviseKey = (lid) => `course-revise:${lid}`;

export const reviseTopics = (lid) => { try { return JSON.parse(sessionStorage.getItem(reviseKey(lid)) || "[]"); } catch { return []; } };

// Opens a revision round: the lesson's quiz questions on the given topics, no hearts, nothing saved.
export function startRevision(lid, topics) {
  try { sessionStorage.setItem(reviseKey(lid), JSON.stringify(topics)); } catch {}
  navigate(`/course/lesson/${lid}#quiz/revise`);
}

const Center = ({ children }) => <div className="flex min-h-dvh flex-col items-center justify-center gap-4 p-6 text-center">{children}</div>;

function TopBar({ onQuit, done, total, right, label }) {
  return (
    <header className="mx-auto flex w-full max-w-[1000px] items-center gap-4 px-4 pt-5 sm:px-6">
      <button onClick={onQuit} className="icon-btn shrink-0" aria-label={label}>
        <Icon name="x" size={26} strokeWidth={2.6} />
      </button>
      <div className="bar h-4" role="progressbar" aria-label="Progress" aria-valuemin={0} aria-valuemax={total} aria-valuenow={done}>
        <span className="bg-green" style={{ width: `${total ? (done / total) * 100 : 0}%` }} />
      </div>
      {right}
    </header>
  );
}

// ---------- Module exam ----------

export function CourseExam({ id, mid, setMe }) {
  const [mod, setMod] = useState(null);
  const [exam, setExam] = useState(null); // {session, questions, items}
  const [answers, setAnswers] = useState({});
  const [at, setAt] = useState(0);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [confirm, setConfirm] = useState(""); // "submit" or "leave"

  useEffect(() => { api.pyModule(id, mid).then(setMod).catch((e) => setError(e.message)); }, [id, mid]);

  async function start() {
    setBusy(true); setError(""); setResult(null);
    try {
      const d = await api.pyExamStart(id, mid);
      const items = d.questions.map((ex, i) => ({ i, ex, perm: prepare(ex), n: 0 }));
      setExam({ ...d, items });
      setAnswers(Object.fromEntries(d.questions.map((q) => [q.id, initialValue(q)])));
      setAt(0);
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  }

  async function submit() {
    setBusy(true); setConfirm("");
    const out = {};
    for (const q of exam.questions) {
      const v = answers[q.id];
      if (isAnswered(q, v)) out[q.id] = v;
    }
    try {
      const r = await api.pyExamSubmit(id, mid, exam.session, out);
      if (r.summary) setMe(r.summary);
      setResult(r); setExam(null);
      scrollTo(0, 0);
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  }

  const back = `/course/m/${mid}`;
  if (error && !exam) return <Center><Mascot size={110} mood="sleepy" /><h1 className="text-2xl font-bold">The exam couldn't open</h1><p className="max-w-md font-normal text-mute">{error}</p><Link to={back} className="btn btn-primary">Back to the module</Link></Center>;
  if (!mod) return <Center><p className="text-lg font-semibold text-mute" role="status">Loading…</p></Center>;
  if (result) return <ExamResult r={result} mod={mod} onRetry={start} busy={busy} />;

  if (!exam) {
    const m = mod.module, size = mod.exam.size, need = Math.ceil(size * mod.passing / 100);
    return (
      <Center>
        <Icon name="flag" size={72} className="text-blue" />
        <p className="eyebrow">Module {m.number}</p>
        <h1 className="text-3xl font-bold">{m.title}: exam</h1>
        <ul className="max-w-md text-left font-normal">
          <li className="flex gap-2"><Icon name="check" size={20} className="mt-0.5 shrink-0 text-green" /> {size} questions from all {m.lessons.length} lessons, drawn fresh each time.</li>
          <li className="flex gap-2"><Icon name="check" size={20} className="mt-0.5 shrink-0 text-green" /> Pass with {mod.passing}%: at least {need} right.</li>
          <li className="flex gap-2"><Icon name="check" size={20} className="mt-0.5 shrink-0 text-green" /> No hearts and no feedback until you submit; then every answer is explained.</li>
          <li className="flex gap-2"><Icon name="check" size={20} className="mt-0.5 shrink-0 text-green" /> You can move between questions and change answers before submitting.</li>
        </ul>
        {!mod.state.assessments && <p className="rounded-xl bg-orange-soft p-3 font-medium text-orange-ink">Pass every lesson quiz in this module first.</p>}
        <div className="flex gap-2">
          <button className="btn btn-primary" onClick={start} disabled={busy || !mod.state.assessments}>{busy ? "Preparing…" : "Start the exam"}</button>
          <Link to={back} className="btn btn-white">Not now</Link>
        </div>
      </Center>
    );
  }

  const item = exam.items[at], q = item.ex;
  const answered = exam.questions.filter((x) => isAnswered(x, answers[x.id])).length;
  const last = at === exam.items.length - 1;
  return (
    <div className="flex min-h-dvh flex-col">
      <TopBar onQuit={() => (answered ? setConfirm("leave") : navigate(back))} label="Leave the exam" done={answered} total={exam.items.length}
        right={<span className="chip shrink-0 tabular-nums">{answered}/{exam.items.length}</span>} />
      <nav className="mx-auto mt-3 flex w-full max-w-[1000px] flex-wrap gap-1.5 px-4 sm:px-6" aria-label="Questions">
        {exam.items.map((it, i) => (
          <button key={i} onClick={() => setAt(i)} aria-current={i === at ? "step" : undefined}
            className={`grid size-10 place-items-center rounded-lg border font-bold ${i === at ? "border-primary bg-primary text-on-primary" : isAnswered(it.ex, answers[it.ex.id]) ? "border-green bg-green-soft text-green-ink" : "border-line bg-card text-mute"}`}
            aria-label={`Question ${i + 1}${isAnswered(it.ex, answers[it.ex.id]) ? ", answered" : ""}`}>{i + 1}</button>
        ))}
      </nav>
      <main className="mx-auto w-full max-w-[720px] flex-1 px-4 pt-6 pb-40 sm:px-6">
        <p className="eyebrow">Question {at + 1} of {exam.items.length}: {TYPE_LABEL[q.type]}</p>
        <h1 className="mt-1 mb-6 text-xl leading-snug font-bold sm:text-2xl"><Rich text={q.prompt} /></h1>
        <Exercise key={q.id} ex={q} item={item} value={answers[q.id]} onChange={(v) => setAnswers((a) => ({ ...a, [q.id]: v }))} checked={false} onSubmit={() => {}} />
        {error && <p className="mt-4 rounded-xl bg-red-soft p-3 font-medium text-red-ink" role="alert">{error}</p>}
      </main>
      <footer className="fixed inset-x-0 bottom-0 z-20 border-t border-line bg-card">
        <div className="mx-auto flex max-w-[1000px] items-center justify-between gap-3 px-4 py-5 sm:px-6">
          <button className="btn btn-white" onClick={() => setAt(at - 1)} disabled={at === 0}><Icon name="back" size={18} strokeWidth={2.6} /> Previous</button>
          {last
            ? <button className="btn btn-primary" onClick={() => (answered < exam.items.length ? setConfirm("submit") : submit())} disabled={busy}>{busy ? "Grading…" : "Submit the exam"}</button>
            : <button className="btn btn-primary" onClick={() => setAt(at + 1)}>Next <Icon name="chevron" size={18} strokeWidth={2.6} /></button>}
        </div>
      </footer>
      {confirm === "submit" && <Confirm title={`Submit with ${exam.items.length - answered} unanswered?`} stay="Keep answering" go="Submit anyway" onStay={() => setConfirm("")} onGo={submit}>Unanswered questions count as wrong.</Confirm>}
      {confirm === "leave" && <Confirm title="Leave the exam?" stay="Keep answering" go="Leave exam" onStay={() => setConfirm("")} onGo={() => navigate(back)}>Your answers will be lost, and this attempt won't count.</Confirm>}
    </div>
  );
}

// An answer in the review: a choice is a sentence, the rest are code or program output.
function GivenAnswer({ type, text }) {
  if (!text) return <p className="font-normal">(no answer)</p>;
  if (type === "choice") return <Rich text={text} className="font-normal" />;
  if (type === "match" && text.includes("\t")) {
    return (
      <ul className="flex flex-col gap-1 font-normal">
        {text.split("\n").map((line, i) => {
          const [left, right] = line.split("\t");
          return <li key={i}><span className="font-mono whitespace-pre-wrap">{left}</span> <span aria-hidden="true">→</span> <span className="whitespace-pre-wrap">{right}</span></li>;
        })}
      </ul>
    );
  }
  const shown = type === "error" ? text.replace(/^Line \d+/, (line) => tr(line)) : outputText(text);
  return <pre className="font-mono whitespace-pre-wrap">{shown}</pre>;
}

function ExamResult({ r, mod, onRetry, busy }) {
  const [open, setOpen] = useState(!r.passed);
  const e = r.earned || {};
  useAnnounced(r.earned);
  const m = mod.module;
  return (
    <div className="mx-auto flex w-full max-w-[760px] flex-col gap-5 px-4 pt-10 pb-16">
      <div className="flex flex-col items-center text-center">
        <Mascot size={130} mood={r.passed ? "happy" : "sleepy"} />
        <h1 className={`mt-2 text-3xl font-bold ${r.passed ? "text-green-ink" : "text-red-ink"}`}>{r.passed ? "Exam passed!" : "Not passed yet"}</h1>
        <p className="mt-1 text-lg font-semibold">{r.correct}/{r.total} correct, {r.score}% {r.passed ? "" : `(you need ${mod.passing}%)`}</p>
        {e.xp > 0 && <p className="font-semibold text-yellow-ink">+{e.xp} XP{e.levelUp ? ". Level up!" : ""}</p>}
        {r.course?.moduleCompleted && <p className="mt-2 rounded-xl bg-yellow-soft px-4 py-2 font-bold text-yellow-ink">Module {m.number} complete! +50 XP and a certificate.</p>}
        {(e.badges || []).length > 0 && <ul className="mt-3 flex flex-wrap justify-center gap-2">{e.badges.map((b) => <li key={b.id} className="flex items-center gap-2 rounded-xl border border-line bg-card px-3 py-2 font-semibold"><BadgeIcon badge={b} size={36} /> {b.title}</li>)}</ul>}
      </div>

      {r.weak.length > 0 && (
        <section className="card" aria-labelledby="weak-h">
          <h2 id="weak-h" className="card-title">Weak areas</h2>
          <p className="mb-3 font-normal text-mute">These lessons had the most mistakes. Revise them, practise their questions, then retake the exam.</p>
          <ul className="flex flex-col gap-2">
            {r.weak.map((w) => (
              <li key={w.lesson} className="rounded-xl border border-line p-3">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="flex-1 font-bold">{w.title}</span>
                  <span className="text-sm font-medium text-red-ink">{w.wrong}/{w.total} wrong</span>
                </div>
                {w.topics.length > 0 && <p className="mt-1 text-sm font-normal text-mute">Topics: {w.topics.map(tr).join(", ")}</p>}
                <div className="mt-2 flex flex-wrap gap-2">
                  <Link to={`/course/lesson/${w.lesson}`} className="btn btn-white min-h-10 px-3 text-sm">Re-read the lesson</Link>
                  <button className="btn btn-primary min-h-10 px-3 text-sm" onClick={() => startRevision(w.lesson, w.topics)}>Revision exercises</button>
                </div>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section className="card" aria-labelledby="rev-h">
        <button className="flex w-full items-center justify-between" aria-expanded={open} onClick={() => setOpen(!open)}>
          <h2 id="rev-h" className="card-title">Review every answer</h2>
          <Icon name="chevron" size={22} className={`transition-transform ${open ? "rotate-90" : ""}`} />
        </button>
        {open && (
          <ol className="mt-3 flex flex-col gap-3">
            {r.items.map((it, i) => (
              <li key={it.id} className={`rounded-xl border p-3 ${it.ok ? "border-green/40" : "border-red/40 bg-red-soft/30"}`}>
                <p className="flex items-start gap-2 font-bold">
                  <Icon name={it.ok ? "check" : "x"} size={20} strokeWidth={2.6} className={`mt-0.5 shrink-0 ${it.ok ? "text-green" : "text-red"}`} />
                  <span>{i + 1}. <Rich text={it.prompt} className="inline" /></span>
                </p>
                {it.code && <CodeView code={it.code} className="mt-2 !p-3 text-[13px]" />}
                {it.stdin && <TypedInput text={it.stdin} className="mt-2" />}
                {!it.ok && (
                  <div className="mt-2 grid grid-cols-1 gap-2 text-sm sm:grid-cols-2">
                    <div><p className="eyebrow text-red-ink">Your answer</p><GivenAnswer type={it.type} text={it.given} /></div>
                    <div><p className="eyebrow text-green-ink">Correct answer</p><GivenAnswer type={it.type} text={it.right} /></div>
                  </div>
                )}
                {it.why && <p className="mt-2 text-sm font-medium text-red-ink">Why yours is wrong: {it.why}</p>}
                {it.explain && <Rich text={it.explain} className="mt-2 text-sm font-normal text-mute" />}
                <p className="mt-1 text-xs font-medium text-mute">{it.lessonTitle}{it.topic && <>: <span>{it.topic}</span></>}</p>
              </li>
            ))}
          </ol>
        )}
      </section>

      <div className="flex flex-wrap justify-center gap-2">
        {!r.passed && <button className="btn btn-primary" onClick={onRetry} disabled={busy}>{busy ? "Preparing…" : "Retake the exam (new questions)"}</button>}
        <Link to={`/course/m/${m.id}`} className={`btn ${r.passed ? "btn-primary" : "btn-white"}`}>Back to the module</Link>
      </div>
    </div>
  );
}
