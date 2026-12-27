import { useMemo, useState } from "react";
import { motion } from "framer-motion";
import { Check, X } from "lucide-react";
import { CodeView, Rich, inline } from "../academy/code.jsx";
import type { QuickQuestion } from "./types";

// One question with instant feedback. The options are shuffled once.
export function Question({ q, onAnswer, onPick }: { q: QuickQuestion; onAnswer?: (right: boolean) => void; onPick?: (option: number) => void }) {
  const [picked, setPicked] = useState<number | null>(null);
  const order = useMemo(() => q.options.map((_, i) => ({ i, r: Math.random() })).sort((a, b) => a.r - b.r).map((x) => x.i), [q]);
  const right = picked === q.answer;
  return (
    <div className="flex flex-col gap-3">
      <div className="font-semibold"><Rich text={q.prompt} /></div>
      {q.code && <CodeView code={q.code} className="!p-3 !text-[13px]" />}
      <div className="flex flex-col gap-2" role="group" aria-label="Answers">
        {order.map((i) => {
          const state = picked === null ? "" : i === q.answer ? "is-right" : i === picked ? "is-wrong" : "is-off";
          return (
            <button key={i} type="button" className={`st-option ${state}`} disabled={picked !== null} onClick={() => { setPicked(i); onAnswer?.(i === q.answer); onPick?.(i); }}>
              <span className="min-w-0 flex-1 whitespace-pre-wrap" translate={q.type === "output" ? "no" : undefined}>{q.type === "output" ? <code>{q.options[i]}</code> : inline(q.options[i])}</span>
              {state === "is-right" && <Check size={18} aria-label="Right answer" />}
              {state === "is-wrong" && <X size={18} aria-label="Your answer" />}
            </button>
          );
        })}
      </div>
      {picked !== null && (
        <motion.div role="status" className={`st-note ${right ? "is-good" : "is-bad"}`} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }}>
          <b className="block">{right ? "Correct!" : "Not quite."}</b>
          {!right && q.whys?.[picked] && <Rich text={q.whys[picked]} />}
          {q.explain && <Rich text={q.explain} />}
        </motion.div>
      )}
    </div>
  );
}
