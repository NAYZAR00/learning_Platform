import { useState } from "react";
import { motion } from "framer-motion";
import { api } from "../api.js";
import { Link } from "../router.jsx";
import { Crumbs, EmptyState, ErrorState, Notice, Skeleton, useLoad } from "../academy/kit.jsx";
import { Bar } from "../academy/ui.jsx";
import { Question } from "./quiz";
import type { Me, QuickQuestion } from "./types";
import "./station.css";

interface Quiz { module: string; number: number; title: string; questions: QuickQuestion[]; done: boolean }
interface Result { score: number; total: number; earned: { xp: number }; summary: Me }

// Three questions a day on something at the learner's level. The server marks
// it and gives the XP, once a day.
export default function MiniQuiz({ id, setMe }: { id: string; setMe: (m: Me) => void }) {
  const [quiz, error, retry] = useLoad(() => api.miniQuiz(id), [id]) as [Quiz | null, Error | null, () => void];
  const [answers, setAnswers] = useState<number[]>([]);
  const [at, setAt] = useState(0);
  const [result, setResult] = useState<Result | null>(null);
  const [failed, setFailed] = useState("");
  const [busy, setBusy] = useState(false);
  if (error) return <ErrorState title="The mini quiz didn't load" error={error.message} onRetry={retry} back={["/", "Go to the home page"]} />;
  if (!quiz) return <Skeleton>Loading the mini quiz…</Skeleton>;

  const total = quiz.questions.length, last = at === total - 1;
  async function next() {
    if (!last) { setAt(at + 1); return; }
    setBusy(true); setFailed("");
    try { const r = await api.finishMiniQuiz(id, quiz!.module, answers) as Result; setResult(r); setMe(r.summary); }
    catch (e) { setFailed((e as Error).message); } finally { setBusy(false); }
  }
  return (
    <div className="mx-auto max-w-[680px]">
      <Crumbs items={[["/", "Home"], [null, "Mini quiz"]]} />
      <h1 className="text-[26px] leading-tight sm:text-3xl">Mini quiz</h1>
      <p className="mt-2 mb-6 text-[17px] text-mute">{quiz.title}</p>
      {result ? (
        <motion.div className="card" initial={{ opacity: 0, scale: 0.97 }} animate={{ opacity: 1, scale: 1 }} role="status">
          <EmptyState mood={result.score === result.total ? "wow" : "happy"} title={result.score === result.total ? "Every answer right!" : `${result.score} of ${result.total} right`}
            action={<><Link to="/" className="btn btn-primary">Back to your missions</Link><Link to={`/course/m/${quiz.module}`} className="btn btn-white">Read about this topic</Link></>}>
            {result.earned.xp > 0 ? `You earned ${result.earned.xp} XP.` : "You've already had today's XP for this quiz. A new one comes tomorrow."}
          </EmptyState>
        </motion.div>
      ) : (
        <div className="card p-5 sm:p-6">
          <div className="mb-5 flex items-center gap-3"><Bar value={at + (answers[at] === undefined ? 0 : 1)} max={total} color="bg-primary" label="Questions answered" /><span className="shrink-0 text-[15px] text-mute">{at + 1} of {total}</span></div>
          <Question key={at} q={quiz.questions[at]} onPick={(i) => setAnswers((a) => { const b = [...a]; b[at] = i; return b; })} />
          {failed && <Notice tone="red" role="alert" className="mt-4">The result wasn't saved: {failed}</Notice>}
          <div className="mt-6 flex justify-end"><button type="button" className="btn btn-primary" disabled={answers[at] === undefined || busy} onClick={next}>{last ? "See the result" : "Next question"}</button></div>
        </div>
      )}
      {quiz.done && !result && <p className="mt-4 text-[15px] text-mute">You've finished today's quiz. You can take it again for practice.</p>}
    </div>
  );
}
