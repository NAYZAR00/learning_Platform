import { Link } from "../router.jsx";
import { Icon } from "../academy/icons.jsx";
import { Mascot } from "../academy/brand.jsx";
import { BadgeIcon } from "../academy/ui.jsx";
import { useAnnounced } from "../academy/seen.js";
import { startRevision } from "../academy/CourseQuiz.jsx";

// How a lesson's quiz went, and what to do about it.
/** @param {{ result: any, total: number, lid: string, onAgain: () => void, onStage: (s: "learn" | "practice") => void }} props */
export default function QuizResult({ result, total, lid, onAgain, onStage }) {
  useAnnounced(result.earned);
  if (result.revise) {
    return (
      <div className="m-auto flex flex-col items-center gap-4 text-center">
        <Mascot size={130} mood="happy" />
        <h1 className="text-3xl font-bold">Revision done</h1>
        <p className="max-w-md font-normal text-mute">You got {result.correct} of {total} right first time. When you feel ready, take the full quiz again.</p>
        <div className="flex flex-wrap justify-center gap-2">
          <button className="btn btn-primary" onClick={onAgain}>Retry the quiz</button>
          <button type="button" className="btn btn-white" onClick={() => onStage("learn")}>Back to the lesson</button>
        </div>
      </div>
    );
  }
  const e = result.earned || {};
  return (
    <div className="flex min-h-full flex-col items-center pt-4 pb-10 text-center">
      <Mascot size={140} mood={result.passed ? "happy" : "sleepy"} className="animate-pop" />
      <h1 className={`mt-3 text-3xl font-bold ${result.passed ? "text-green-ink" : "text-red-ink"}`}>{result.passed ? (result.score === 100 ? "Perfect quiz!" : "Quiz passed!") : "Not passed yet"}</h1>
      <p className="mt-1 text-lg font-semibold">{result.correct}/{total} right first time, {result.score}% {result.passed ? "" : "(you need 80%)"}</p>
      {e.xp > 0 && <p className="mt-1 font-semibold text-yellow-ink">+{e.xp} XP{e.streak ? `, ${e.streak}-day streak` : ""}{e.levelUp ? ". Level up!" : ""}</p>}
      {(e.badges || []).length > 0 && (
        <ul className="mt-4 flex flex-wrap justify-center gap-2">{e.badges.map((b) => <li key={b.id} className="flex items-center gap-2 rounded-xl border border-line bg-card px-3 py-2 font-semibold"><BadgeIcon badge={b} size={36} /> {b.title}</li>)}</ul>
      )}
      {result.weak.length > 0 && (
        <section className="card mt-6 w-full max-w-lg text-left" aria-labelledby="weak-h">
          <h2 id="weak-h" className="card-title">Topics to review</h2>
          <ul className="mt-2 flex flex-col gap-1.5">
            {result.weak.map((w) => <li key={w.topic} className="flex items-center justify-between rounded-lg bg-red-soft px-3 py-2 font-medium text-red-ink"><span>{w.topic}</span><span className="text-sm">{w.count} missed</span></li>)}
          </ul>
          <p className="mt-3 text-sm font-normal text-mute">Re-read those parts of the lesson, then practise just those questions (no hearts, nothing saved).</p>
          <button className="btn btn-primary mt-3 w-full" onClick={() => startRevision(lid, result.weak.map((w) => w.topic))}>Revision exercises on these topics</button>
        </section>
      )}
      <div className="mt-6 flex flex-wrap justify-center gap-2">
        {result.passed && result.next && <Link to={`/course/lesson/${result.next.id}`} className="btn btn-primary">Next mission: {result.next.title} <Icon name="chevron" size={18} strokeWidth={2.6} /></Link>}
        {!result.passed && <button className="btn btn-primary" onClick={onAgain}>Retry the quiz</button>}
        <button type="button" className="btn btn-white" onClick={() => onStage(result.passed ? "practice" : "learn")}>{result.passed ? "Do the coding exercises" : "Re-read the lesson"}</button>
      </div>
    </div>
  );
}
