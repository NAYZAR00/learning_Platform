import { useEffect, useMemo, useRef, useState } from "react";
import { BookOpenCheck, Bug, ChevronRight, CircleHelp, MessageCircle, Play, Send, Square, Target, Trash2 } from "lucide-react";
import { api } from "../api.js";
import { Daily } from "./Daily";
import { Link } from "../router.jsx";
import { Rich } from "../academy/code.jsx";
import { addOutput, runPython } from "../python.js";
import { tr } from "../i18n/index.js";
import { explainError } from "./errors";
import { MODULES, type ModuleId } from "./modules";
import { Question } from "./quiz";
import { Meter, TabBody, Tabs, type Tab } from "./ui";
import { useChat, type ChatMode } from "./useChat";
import type { Me, Practice, PyCourse, QuickQuestion } from "./types";

export type AssistantTab = "ask" | "homework" | "errors" | "quiz" | "daily";
export const TABS: Tab<AssistantTab>[] = [
  { id: "ask", label: "Ask", icon: MessageCircle },
  { id: "homework", label: "Homework", icon: BookOpenCheck },
  { id: "errors", label: "Errors", icon: Bug },
  { id: "quiz", label: "Quiz", icon: CircleHelp },
  { id: "daily", label: "Daily", icon: Target },
];

interface Props {
  id: string; me: Me; py: PyCourse | null; practice: Practice | null; module: ModuleId;
  tab: AssistantTab; onTab: (t: AssistantTab) => void;
  first?: string; // a question typed on the home page
}

export default function AssistantPanel(p: Props) {
  const [tutor, setTutor] = useState<{ left: number; available: boolean } | null>(null);
  useEffect(() => { api.tutorStatus(p.id).then(setTutor).catch(() => {}); }, [p.id]);
  const onLeft = (left: number) => setTutor((t) => ({ available: true, ...t, left }));
  const chat = { id: p.id, left: tutor?.left ?? null, available: tutor?.available ?? true, onLeft };
  return (
    <section className="card" aria-label="AI learning assistant">
      <Tabs name="assist" label="AI learning assistant" tabs={TABS} value={p.tab} onChange={p.onTab} />
      {tutor?.available && p.tab !== "quiz" && p.tab !== "daily" && <p className="mt-3 text-right text-sm text-mute">{tutor.left} {tutor.left === 1 ? "message" : "messages"} left today</p>}
      <TabBody name="assist" tab={p.tab}>
        {p.tab === "ask" && <Chat {...chat} mode="ask" py={p.py} greeting="Hi, I'm Pip. Ask me anything about Python and I'll show you with a small example."
          ideas={["What is a variable?", "Show me an example of a function", "When do I use a list or a dictionary?"]} first={p.first} placeholder="Ask a Python question…" />}
        {p.tab === "homework" && <Chat {...chat} mode="homework" greeting="Paste your task and what you've tried. I won't write the answer, but we'll get there step by step."
          ideas={["Help me understand the task", "Where should I start?", "Check my plan"]} placeholder="Describe your homework…" />}
        {p.tab === "errors" && <Errors {...chat} />}
        {p.tab === "quiz" && <Quiz start={p.module} />}
        {p.tab === "daily" && <div className="*:border-0 *:p-0 *:shadow-none"><Daily me={p.me} practice={p.practice} /></div>}
      </TabBody>
    </section>
  );
}

interface ChatProps { id: string; left: number | null; available: boolean; onLeft: (n: number) => void }

function Messages({ chat }: { chat: ReturnType<typeof useChat> }) {
  return (
    <>
      {chat.msgs.map((m, i) => m.role === "user"
        ? <p key={i} className="st-me" translate="no">{m.text}</p>
        : <div key={i} className="st-pip">{m.text ? <Rich text={m.text} /> : <span role="status">Pip is thinking…</span>}</div>)}
      {chat.error && <div className="st-note is-bad" role="alert"><Rich text={chat.error} /></div>}
    </>
  );
}

// Lessons whose title or module shares words with the question.
function related(py: PyCourse | null, text: string) {
  const words = text.toLowerCase().match(/[a-z]{3,}/g)?.filter((w) => !/^(what|when|how|does|the|and|for|use|with|why|can|you|python|are|this|that|work)$/.test(w)) || [];
  if (!py || !words.length) return [];
  const stems = words.map((w) => w.replace(/(ies|es|s)$/, ""));
  return py.course.modules.flatMap((m) => m.lessons.map((l) => ({ m, l, hits: stems.filter((s) => l.title.toLowerCase().includes(s)).length })))
    .filter((x) => x.hits).sort((a, b) => b.hits - a.hits || a.m.number - b.m.number).slice(0, 3);
}

function Chat({ id, left, available, onLeft, mode, greeting, ideas, placeholder, py = null, first = "" }: ChatProps & { first?: string; mode: ChatMode; greeting: string; ideas: string[]; placeholder: string; py?: PyCourse | null }) {
  const chat = useChat(id, mode, onLeft);
  const [draft, setDraft] = useState(first);
  const [asked, setAsked] = useState("");
  const list = useRef<HTMLDivElement>(null);
  const off = !available || left === 0;
  useEffect(() => { list.current?.scrollTo({ top: list.current.scrollHeight, behavior: "smooth" }); }, [chat.msgs, chat.error]);
  const links = useMemo(() => related(py, asked), [py, asked]);
  async function send(english: string, shown = english) {
    if (chat.busy || off || !shown.trim()) return;
    setAsked(english); setDraft("");
    if (!(await chat.send(shown)) && english === shown) setDraft(shown); // keep the question to try again
  }
  // A question typed on the home page is sent as soon as the tutor is known to
  // be there. Until then, and when it isn't, it waits in the box.
  const waiting = useRef(first);
  useEffect(() => {
    if (!waiting.current || left === null || off) return;
    const q = waiting.current;
    waiting.current = "";
    send(q);
  });
  return (
    <div className="st-chat">
      <div ref={list} className="st-msgs" aria-live="polite">
        {!available ? <p className="st-pip">The tutor is switched off on this server.</p> : <p className="st-pip">{greeting}</p>}
        <Messages chat={chat} />
        {links.length > 0 && !chat.busy && (
          <div>
            <p className="mb-2 text-sm text-mute">Lessons about this</p>
            <div className="flex flex-col gap-2">{links.map(({ m, l }) => <Link key={l.id} to={`/course/lesson/${l.id}`} className="st-row"><span className="min-w-0 flex-1"><span className="block">{l.title}</span><span className="block text-sm text-mute">Module {m.number}</span></span><ChevronRight size={18} aria-hidden="true" /></Link>)}</div>
          </div>
        )}
        {chat.msgs.length === 0 && !off && <div className="flex flex-col items-start gap-2">{ideas.map((q) => <button key={q} type="button" className="st-idea" disabled={chat.busy} onClick={() => send(q, tr(q) as string)}>{q}</button>)}</div>}
      </div>
      <form className="st-send" onSubmit={(e) => { e.preventDefault(); send(draft); }}>
        <label className="sr-only" htmlFor={`q-${mode}`}>Your question</label>
        <textarea className="field" id={`q-${mode}`} rows={2} maxLength={2000} value={draft} disabled={off} placeholder={left === 0 ? "No messages left today" : placeholder}
          onChange={(e) => { waiting.current = ""; setDraft(e.target.value); }} onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); send(draft); } }} />
        <div className="flex flex-col gap-1.5">
          <button type="submit" className="btn btn-primary !px-3" aria-label="Send" disabled={off || chat.busy || !draft.trim()}><Send size={18} aria-hidden="true" /></button>
          {chat.msgs.length > 0 && <button type="button" className="btn btn-white !px-3" aria-label="Clear the chat" title="Clear the chat" onClick={() => { chat.clear(); setAsked(""); }}><Trash2 size={16} aria-hidden="true" /></button>}
        </div>
      </form>
    </div>
  );
}

type Out = { type: string; text: string };
const BROKEN = 'scores = [12, 18, 9]\ntotal = 0\nfor s in scores:\n    total += s\nprint("Average: " + total / len(scores))';

// Runs the learner's code in the browser's Python, away from the server, and
// explains the error from the built-in guide. Pip can explain it in more depth.
function Errors({ id, left, available, onLeft }: ChatProps) {
  const chat = useChat(id, "error", onLeft);
  const [code, setCode] = useState("");
  const [pasted, setPasted] = useState("");
  const [out, setOut] = useState<Out[]>([]);
  const [state, setState] = useState<"" | "running" | "done" | "failed">("");
  const [status, setStatus] = useState("");
  const stop = useRef<(() => void) | null>(null);
  useEffect(() => () => stop.current?.(), []);

  function run() {
    let list: Out[] = [];
    setOut([]); setPasted(""); setState("running"); setStatus("Running…"); chat.clear();
    stop.current = runPython(code, [], (ev: { type: string; text?: string }) => {
      if (ev.type === "status") setStatus(ev.text || "");
      else if (ev.type === "out" || ev.type === "err") setOut((list = addOutput(list, { type: ev.type, text: ev.text || "" })));
      else if (ev.type === "done") setState("done");
      else if (ev.type === "error") {
        const text = ev.text || "", at = text.indexOf('  File "<exec>"');
        setPasted(at >= 0 ? text.slice(at).replaceAll('File "<exec>"', "Your code") : text);
        setState("failed");
      }
    });
  }
  const found = useMemo(() => explainError(pasted), [pasted]);
  const bad = found?.line ? code.split("\n")[found.line - 1] : undefined;
  return (
    <div className="flex flex-col gap-3">
      <p className="text-mute">Run your code here to find the error, or paste an error message you already have.</p>
      <label className="font-semibold" htmlFor="err-code">Your code</label>
      <textarea id="err-code" className="field st-code" rows={7} spellCheck={false} autoCapitalize="off" autoCorrect="off" value={code} onChange={(e) => setCode(e.target.value)} placeholder={BROKEN} />
      <div className="flex flex-wrap gap-2">
        {state === "running"
          ? <button type="button" className="btn btn-primary" onClick={() => { stop.current?.(); setState(""); }}><Square size={16} aria-hidden="true" /> Stop</button>
          : <button type="button" className="btn btn-primary" disabled={!code.trim()} onClick={run}><Play size={16} aria-hidden="true" /> Run and explain</button>}
        {!code && <button type="button" className="btn btn-white" onClick={() => setCode(BROKEN)}>Try an example</button>}
      </div>
      {state === "running" && <p role="status" className="text-mute">{status}</p>}
      {out.length > 0 && <pre className="st-out" aria-label="Output">{out.map((o) => o.text).join("")}</pre>}
      {state === "done" && <p className="st-note is-good" role="status">It ran without an error.</p>}
      <label className="font-semibold" htmlFor="err-text">Error message</label>
      <textarea id="err-text" className="field st-code" rows={3} spellCheck={false} value={pasted} onChange={(e) => { setPasted(e.target.value); setState(""); }} placeholder="NameError: name 'x' is not defined" />
      {found && (
        <div className="st-note" role="status">
          <b className="block text-blue-ink" translate="no">{found.type}</b>
          <p>{found.means}</p>
          {bad?.trim() && <p className="mt-2">Look at line {found.line}: <code>{bad.trim()}</code></p>}
          <p className="mt-2">{found.fix}</p>
        </div>
      )}
      {available && (pasted.trim() || code.trim()) && state !== "running" && (
        <button type="button" className="btn btn-white self-start" disabled={chat.busy || left === 0} onClick={() => chat.send(tr("Explain what is wrong with my code.") as string, { code, error: pasted })}>Ask Pip to explain more</button>
      )}
      <Messages chat={chat} />
    </div>
  );
}

function Quiz({ start }: { start: ModuleId }) {
  const [mod, setMod] = useState<ModuleId>(start);
  const [round, setRound] = useState(0); // 0: choosing a topic
  const [qs, setQs] = useState<QuickQuestion[] | null>(null);
  const [at, setAt] = useState(0);
  const [right, setRight] = useState(0);
  const [answered, setAnswered] = useState(false);
  const [error, setError] = useState(false);
  const m = MODULES.find((x) => x.id === mod)!;
  useEffect(() => { if (!round) setMod(start); }, [start]);
  useEffect(() => {
    if (!round) return;
    let live = true;
    setQs(null); setAt(0); setRight(0); setAnswered(false); setError(false);
    api.quickQuiz(m.course[Math.floor(Math.random() * m.course.length)], 5).then((d: { questions: QuickQuestion[] }) => { if (live) setQs(d.questions); }).catch(() => { if (live) setError(true); });
    return () => { live = false; };
  }, [round]);

  if (!round) return (
    <div className="flex flex-col gap-3">
      <p className="text-mute">Five quick questions with instant feedback. This is a warm-up; the quizzes inside lessons earn XP.</p>
      <div className="flex flex-col gap-2" role="radiogroup" aria-label="Topic">
        {MODULES.map((x) => (
          <button key={x.id} type="button" role="radio" aria-checked={x.id === mod} className="st-option" onClick={() => setMod(x.id)}>
            <x.icon size={19} className="text-mute" aria-hidden="true" /><span className="flex-1">{x.title}</span>
          </button>
        ))}
      </div>
      <button type="button" className="btn btn-primary self-start" onClick={() => setRound(1)}>Start the quiz</button>
    </div>
  );
  if (error) return <div className="flex flex-col items-start gap-3"><p className="st-note is-bad" role="alert">The questions didn't load.</p><button type="button" className="btn btn-white" onClick={() => setRound(round + 1)}>Try again</button></div>;
  if (!qs) return <p role="status" className="text-mute">Loading the questions…</p>;
  if (at >= qs.length) return (
    <div className="flex flex-col gap-4" role="status">
      <p className="text-3xl font-bold">{right} / {qs.length}</p>
      <p>{right === qs.length ? "Perfect score. You're ready for the real thing." : right >= 3 ? "Good work. One more round will make it stick." : "A good start. Read the lessons on this topic, then try again."}</p>
      <div className="flex flex-wrap gap-2">
        <button type="button" className="btn btn-primary" onClick={() => setRound(round + 1)}>Play again</button>
        <button type="button" className="btn btn-white" onClick={() => setRound(0)}>Choose a topic</button>
      </div>
    </div>
  );
  return (
    <div className="flex flex-col gap-4">
      <div><p className="mb-2 text-sm text-mute">Question {at + 1} of {qs.length}</p><Meter value={at + (answered ? 1 : 0)} max={qs.length} label="Quiz progress" /></div>
      <Question key={qs[at].id} q={qs[at]} onAnswer={(ok) => { setAnswered(true); if (ok) setRight((n) => n + 1); }} />
      {answered && <button type="button" autoFocus className="btn btn-primary self-start" onClick={() => { setAt(at + 1); setAnswered(false); }}>{at + 1 < qs.length ? "Next question" : "See your score"}</button>}
    </div>
  );
}

