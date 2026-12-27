import { useEffect, useRef, useState } from "react";
import { api, askTutor } from "../api.js";
import { Icon } from "./icons.jsx";
import { Mascot } from "./brand.jsx";
import { Rich } from "./code.jsx";
import { CloseButton, Dialog, Notice } from "./kit.jsx";
import { tr } from "../i18n/index.js";

// Describes what the learner has done on the current exercise, in words the
// tutor can read. Values are indexes into the exercise's own lists.
export function describeAttempt(ex, value, feedback) {
  if (!ex) return "";
  const lines = [];
  const all = [...(ex.lines || []), ...(ex.distractors || [])];
  switch (ex.type) {
    case "choice": case "output":
      if (value != null) lines.push(`Chosen option: ${ex.options[value]}`);
      break;
    case "error":
      if (value != null) lines.push(`Tapped line ${value + 1}: ${ex.code.split("\n")[value]}`);
      break;
    case "blanks":
      if (value?.some((b) => b !== null)) lines.push(`Words placed in the gaps: ${value.map((b) => (b === null ? "(empty)" : ex.bank[b])).join(", ")}`);
      break;
    case "arrange":
      if (value?.length) lines.push(`Lines in their order so far:\n${value.map((i) => all[i]).join("\n")}`);
      break;
    case "match":
      if (value) lines.push(`Pairs matched: ${value.matched.length} of ${ex.pairs.length}, wrong tries so far: ${value.mistakes}`);
      break;
    case "write":
      if (value) {
        lines.push(`Their code:\n${value.code}`);
        if (value.error) lines.push(`Running it raised: ${value.error}`);
        if (value.output) lines.push(`It printed:\n${value.output.slice(0, 1500)}`);
        const failed = (value.results || []).filter((t) => !t.ok);
        if (value.results) lines.push(failed.length
          ? `Failing tests:\n${failed.map((t) => `- ${t.hidden ? "a hidden test" : t.name}${t.msg ? `: ${t.msg}` : ""}`).join("\n")}`
          : "All tests passed.");
      }
      break;
  }
  if (feedback) lines.push(feedback.ok ? "They checked it: correct." : "They checked it: wrong.");
  else if (lines.length) lines.push("They haven't checked this answer yet.");
  return lines.join("\n");
}

// Ask Pip in a lesson: hints, never answers. One conversation per exercise.
export function TutorPanel({ id, lessonId, exercise, attempt, wrong, onClose }) {
  const ideas = [
    "Give me a hint",
    exercise < 0 ? "Explain the example step by step" : "Explain the idea behind this",
    ...(wrong ? ["Why was my answer wrong?"] : []),
  ];
  return (
    <ChatPanel id={id} topic={exercise} ideas={ideas} onClose={onClose}
      greeting="Hi! I'm Pip. I won't hand you the answer, but I'll help you find it. What's tricky?"
      placeholder="Ask about this exercise…"
      ask={(messages, onEvent, signal) => askTutor(id, lessonId, { exercise, attempt: attempt(), messages }, onEvent, signal)} />
  );
}

// A chat drawer with Pip. `ask(messages, onEvent, signal)` streams a reply;
// a new `topic` starts a new conversation.
export function ChatPanel({ id, topic, ideas, greeting, placeholder, ask, onClose, title = "Ask Pip", subtitle = "Hints, not answers" }) {
  const [msgs, setMsgs] = useState([]); // {role: "user"|"tutor", text}
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [left, setLeft] = useState(null);
  const [available, setAvailable] = useState(true);
  const list = useRef(null);
  const input = useRef(null);
  const abort = useRef(null);

  useEffect(() => {
    api.tutorStatus(id).then((s) => { setLeft(s.left); setAvailable(s.available); }).catch(() => {});
    return () => abort.current?.abort();
  }, []);
  useEffect(() => { setMsgs([]); setError(""); abort.current?.abort(); }, [topic]);
  useEffect(() => { list.current?.scrollTo({ top: list.current.scrollHeight }); }, [msgs]);

  async function send(text) {
    text = text.trim();
    if (!text || busy) return;
    setDraft("");
    setError("");
    const history = [...msgs, { role: "user", text }];
    setMsgs([...history, { role: "tutor", text: "" }]);
    setBusy(true);
    const ctrl = new AbortController();
    abort.current = ctrl;
    let reply = "";
    try {
      await ask(history, (ev) => {
        if (ev.text) {
          reply += ev.text;
          setMsgs([...history, { role: "tutor", text: reply }]);
        }
        if (ev.left != null) setLeft(ev.left);
        if (ev.error) {
          setError(ev.error);
          // Drop the unanswered question (and any discarded partial reply) so the chat stays valid.
          if (ev.discard || !reply) setMsgs(msgs);
        }
      }, ctrl.signal);
    } catch (e) {
      if (e.name !== "AbortError") { setError("Pip couldn't be reached. Check your connection and try again."); setMsgs(msgs); }
    } finally {
      setBusy(false);
      input.current?.focus();
    }
  }

  return (
    <Dialog onClose={onClose} side="right" labelledby="tutor-h">
        <header className="flex items-center gap-3 border-b border-line px-5 py-4">
          <Mascot size={44} />
          <div className="min-w-0 flex-1">
            <h2 id="tutor-h" className="text-lg leading-tight font-bold">{title}</h2>
            <p className="text-sm font-normal text-mute">
              <span>{subtitle}</span>{left != null && <>. {left} {left === 1 ? "message" : "messages"} left today</>}
            </p>
          </div>
          <CloseButton onClick={onClose} label="Close the tutor" />
        </header>

        <div ref={list} className="flex flex-1 flex-col gap-3 overflow-y-auto px-5 py-4" aria-live="polite">
          {!available ? (
            <p className="rounded-xl bg-page p-4 font-normal text-mute">Pip's chat is switched off on this server. The hints and explanations in the lessons still work.</p>
          ) : msgs.length === 0 ? (
            <div className="flex flex-col gap-3">
              <p className="rounded-xl rounded-tl-md bg-blue-soft p-4 text-ink">{greeting}</p>
              <div className="flex flex-wrap gap-2">
                {ideas.map((q) => (
                  <button key={q} onClick={() => send(tr(q))} disabled={left === 0} className="min-h-11 rounded-xl border border-line px-3.5 py-1.5 text-left text-blue-ink hover:border-primary hover:bg-blue-soft disabled:opacity-50">
                    {q}
                  </button>
                ))}
              </div>
            </div>
          ) : msgs.map((m, i) => (
            m.role === "user" ? (
              <p key={i} className="max-w-[85%] self-end rounded-xl rounded-tr-md bg-primary px-4 py-2.5 whitespace-pre-wrap text-on-primary" translate="no">{m.text}</p>
            ) : (
              <div key={i} className="max-w-[92%] self-start rounded-xl rounded-tl-md bg-page px-4 py-2.5 font-normal text-ink">
                {m.text ? <Rich text={m.text} className="leading-relaxed [&_code]:rounded [&_code]:bg-card [&_code]:px-1" /> : <span className="text-mute" role="status">Pip is thinking…</span>}
              </div>
            )
          ))}
          {error && <Notice tone="red" role="alert"><Rich text={error} /></Notice>}
        </div>

        <form className="flex items-end gap-2 border-t border-line p-3" onSubmit={(e) => { e.preventDefault(); send(draft); }}>
          <label htmlFor="tutor-q" className="sr-only">Your question</label>
          <textarea id="tutor-q" ref={input} rows={1} value={draft} maxLength={2000}
            onChange={(e) => setDraft(e.target.value)}
            onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); send(draft); } }}
            placeholder={left === 0 ? "No messages left today" : placeholder}
            disabled={!available || left === 0}
            data-focus className="field max-h-32 min-h-12 flex-1 resize-none" />
          <button type="submit" className="btn btn-primary h-12 px-4" disabled={busy || !draft.trim() || left === 0} aria-label="Send">
            <Icon name="chevron" size={20} strokeWidth={2.6} />
          </button>
        </form>
    </Dialog>
  );
}
