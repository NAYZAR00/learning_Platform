import { useEffect, useState } from "react";
import { grade, initialValue, isAnswered, prepare } from "../academy/Exercises.jsx";

// One round of questions: a wrong one comes back at the end, until all are right.
// A mission's place is kept in this browser, so leaving loses nothing.

export interface Exercise { type: string; prompt: string; code?: string; starter?: string; hint?: string; explain?: string; stdin?: string; whys?: Record<string, string>; [k: string]: unknown }
export interface Question { i: number; ex: Exercise }
interface Item extends Question { perm: unknown; n: number }
export interface Feedback { ok: boolean; text: string; why?: string }
interface Saved { sig: string; done: number[]; first: Record<number, boolean>; code: Record<number, string> }
export interface WriteValue { code: string; results: { name: string; ok: boolean; msg?: string }[] | null; output: string; error?: string }

const PRAISE = ["Nice work!", "Correct!", "Great job!", "You got it!", "Excellent!", "Spot on!"];

const signature = (qs: Question[]) => qs.map((q) => `${q.i}:${q.ex.type}:${q.ex.prompt.length}:${(q.ex.code ?? "").length}`).join("|");
function load(key: string, sig: string): Saved {
  const none = { sig, done: [], first: {}, code: {} };
  if (!key) return none;
  try { const s = JSON.parse(localStorage.getItem(key) || "null"); return s?.sig === sig ? s : none; } catch { return none; } // the lesson was edited: start again
}
export const forget = (key: string) => { try { localStorage.removeItem(key); } catch { /* nothing kept */ } };

export function useRound(questions: Question[], { key = "", onWrong }: { key?: string; onWrong: () => Promise<void> }) {
  const [saved, setSaved] = useState(() => load(key, signature(questions)));
  const [queue, setQueue] = useState<Item[]>(() => questions.filter((q) => !saved.done.includes(q.i)).map((q) => ({ ...q, perm: prepare(q.ex), n: 0 })));
  const item = queue[0] as Item | undefined, qkey = item ? `${item.i}-${item.n}` : "";
  const start = (it?: Item) => { const v = it ? initialValue(it.ex) : null; return it?.ex.type === "write" && saved.code[it.i] ? { ...(v as WriteValue), code: saved.code[it.i] } : v; };
  const [answer, setAnswer] = useState(() => ({ key: qkey, v: start(item) as unknown }));
  const [feedback, setFeedback] = useState<Feedback | null>(null);
  const [busy, setBusy] = useState("");
  if (answer.key !== qkey) setAnswer({ key: qkey, v: start(item) }); // the next question starts empty

  useEffect(() => { if (key) try { localStorage.setItem(key, JSON.stringify(saved)); } catch { /* not kept */ } }, [saved]);

  const value = answer.v;
  const setValue = (v: unknown) => {
    setAnswer({ key: qkey, v });
    if (item?.ex.type === "write") setSaved((s) => ({ ...s, code: { ...s.code, [item.i]: (v as WriteValue).code } }));
  };
  const ready = !!item && answer.key === qkey && isAnswered(item.ex, value);

  async function check() {
    if (!item || !ready || feedback || busy) return;
    setBusy("Checking…");
    const g = await grade(item.ex, value, item, setBusy) as { ok: boolean; value?: unknown; firstTry?: boolean };
    if (g.value) setAnswer({ key: qkey, v: g.value });
    setSaved((s) => ({ ...s, first: item.i in s.first ? s.first : { ...s.first, [item.i]: g.ok && g.firstTry !== false }, done: g.ok ? [...s.done, item.i] : s.done }));
    if (!g.ok) await onWrong();
    setBusy("");
    const choice = item.ex.type === "choice" || item.ex.type === "output";
    setFeedback(g.ok ? { ok: true, text: PRAISE[Math.floor(Math.random() * PRAISE.length)] }
      : { ok: false, why: choice ? item.ex.whys?.[String(value)] : undefined, text: item.ex.type === "write" ? "Not quite. Read the failing tests, change your code and try again." : "Not quite." });
  }

  function next() {
    if (!item || !feedback) return;
    setFeedback(null);
    if (!feedback.ok && item.ex.type === "write") return; // the same code, again
    setQueue(feedback.ok ? queue.slice(1) : [...queue.slice(1), { ...item, perm: prepare(item.ex), n: item.n + 1 }]);
  }

  const total = questions.length, left = new Set(queue.map((q) => q.i)).size;
  return { item, qkey, value, setValue, ready, feedback, busy, check, next, total, done: total - left, finished: left === 0, first: saved.first };
}
export type Round = ReturnType<typeof useRound>;
