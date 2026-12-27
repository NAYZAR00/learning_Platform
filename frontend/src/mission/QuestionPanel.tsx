import { useEffect, useRef } from "react";
import { Icon } from "../academy/icons.jsx";
import { Rich } from "../academy/code.jsx";
import { Exercise, TYPE_LABEL, rightAnswer } from "../academy/Exercises.jsx";
import { Ring } from "../academy/ui.jsx";
import type { Hearts } from "./MissionFrame";
import type { Round, WriteValue } from "./useRound";
import Workbench from "./Workbench";

// The question that is open. For "write the code" the answer is written in the
// editor (AnswerBench), so here is only the task.
export function QuestionPanel({ round, quiet = false, recap }: { round: Round; quiet?: boolean; recap?: string | false }) {
  const { item, value, setValue, feedback, busy, ready, check, next } = round;
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => { // Enter checks, then goes on
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement;
      if (quiet || e.key !== "Enter" || t.tagName === "TEXTAREA" || !(t === document.body || t.id === "mission" || box.current?.contains(t))) return;
      e.preventDefault();
      if (feedback) next(); else check();
    };
    addEventListener("keydown", onKey);
    return () => removeEventListener("keydown", onKey);
  });
  if (!item) return null;
  const ex = item.ex, write = ex.type === "write", ok = feedback?.ok;
  const answer = feedback && !ok ? rightAnswer(ex) : "";
  return (
    <div ref={box} className="mission-question">
      <div className="flex items-center justify-between gap-3">
        <p className="eyebrow">{(TYPE_LABEL as Record<string, string>)[ex.type]}</p>
        <p className="text-sm text-mute tabular-nums">{`${round.done} of ${round.total} right`}</p>
      </div>
      {item.n > 0 && <p className="mt-1 flex items-center gap-1.5 text-sm font-semibold text-orange-ink"><Icon name="sparkle" size={16} /> Previous mistake</p>}
      <h1 className="mt-1 mb-5 text-xl leading-snug font-bold sm:text-[22px]"><Rich text={ex.prompt} /></h1>
      {!write && <Exercise key={round.qkey} ex={ex} item={item} value={value} onChange={setValue} checked={!!feedback} onSubmit={check} />}
      {write && !feedback && <p className="text-mute">Write your answer in the editor, then check it.</p>}
      {recap && <details className="mt-5"><summary className="link inline-flex min-h-10 items-center">Read the explanation again</summary><Rich text={recap} className="mt-2" /></details>}
      {(feedback || !write) && (
        <div className={`mission-answer ${!feedback ? "" : ok ? "is-right" : "is-wrong"}`} aria-live="polite">
          {feedback ? (
            <div className="max-h-[38vh] min-w-0 flex-1 overflow-y-auto">
              <p className="flex items-center gap-2 text-lg font-bold"><Icon name={ok ? "check" : "x"} size={22} strokeWidth={2.8} />{feedback.text}</p>
              {feedback.why && <p className="mt-1">Why that's wrong: <Rich text={feedback.why} className="inline" /></p>}
              {answer && <p className="mt-1">Correct answer: <span className="font-mono whitespace-pre-wrap" translate={ex.type === "choice" ? undefined : "no"}>{answer}</span></p>}
              {ex.explain && (ok || !write) && <Rich text={ex.explain} className="mt-1 text-[15px]" />}
            </div>
          ) : <span className="flex-1 text-sm text-mute">{busy}</span>}
          {feedback
            ? <button key="next" type="button" className={`btn shrink-0 ${ok ? "btn-primary" : "btn-danger"}`} onClick={next} autoFocus>{!ok && write ? "Try again" : "Continue"}</button>
            : <button key="check" type="button" className="btn btn-primary shrink-0 sm:min-w-36" disabled={!ready || !!busy} onClick={check}>{busy ? "Checking…" : "Check"}</button>}
        </div>
      )}
    </div>
  );
}

// The editor while a "write the code" question is open.
export function AnswerBench({ round, onRan }: { round: Round; onRan?: () => void }) {
  const ex = round.item!.ex, v = round.value as WriteValue;
  return (
    <Workbench code={v.code} start={ex.starter ?? ""} onCode={(code) => round.setValue({ ...v, code, results: null, error: "" })} hint={ex.hint} onRan={onRan}
      action={{ label: "Check", busy: !!round.busy, disabled: !round.ready || !!round.feedback, onClick: round.check }}>
      {v.error && <p className="rounded-xl bg-red-soft p-3 font-mono text-sm text-red-ink" role="alert">{v.error}</p>}
      {v.results && (
        <ul className="flex flex-col gap-1.5" aria-label="Test results">
          {v.results.map((t, i) => (
            <li key={i} className={`flex items-start gap-2 rounded-lg px-3 py-2 text-sm font-medium ${t.ok ? "bg-green-soft text-green-ink" : "bg-red-soft text-red-ink"}`}>
              <Icon name={t.ok ? "check" : "x"} size={18} strokeWidth={2.6} className="mt-px shrink-0" />
              <span className="min-w-0"><span className="block">{t.name}</span>{t.msg && <span className="block font-mono font-normal break-words">{t.msg}</span>}</span>
            </li>
          ))}
        </ul>
      )}
    </Workbench>
  );
}

// Beside a quiz question. The editor is away: the point is to work it out.
export function QuizSide({ round, hearts, free, rule }: { round: Round; hearts: Hearts; free: boolean; rule: string }) {
  return (
    <div className="flex flex-col items-center gap-5 pt-6 text-center">
      <Ring value={round.done} max={round.total} size={148} stroke={12} color="var(--color-primary)" label={`${round.done} of ${round.total} right`}>
        <span className="font-display text-3xl font-semibold tabular-nums">{round.done}/{round.total}</span>
      </Ring>
      <p className="max-w-[34ch] text-mute">{rule}</p>
      <p className="flex items-center gap-1.5" aria-hidden="true">{free ? <Icon name="heart" size={26} className="text-blue" /> : [1, 2, 3, 4, 5].map((n) => <Icon key={n} name="heart" size={26} className={n <= hearts.count ? "text-red" : "text-locked"} />)}</p>
      <p className="max-w-[34ch] text-[15px] text-mute">{free ? "You've finished this one, so wrong answers cost no hearts." : "A wrong answer costs a heart. One comes back every 30 minutes."}</p>
      <p className="max-w-[34ch] text-[15px] text-mute">The editor is closed during the quiz. Work it out in your head, or read the lesson again: your place is kept.</p>
    </div>
  );
}
