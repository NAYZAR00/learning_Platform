import { useEffect, useRef, useState } from "react";
import { askStation } from "../api.js";
import type { ChatEvent, ChatMessage } from "./types";

export type ChatMode = "ask" | "homework" | "error";

// One conversation with Pip. Replies stream in; a failed question is removed
// again, so the messages always alternate.
export function useChat(id: string, mode: ChatMode, onLeft: (left: number) => void) {
  const [msgs, setMsgs] = useState<ChatMessage[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const abort = useRef<AbortController | null>(null);
  useEffect(() => () => abort.current?.abort(), []);

  // Returns false when the question wasn't answered.
  async function send(text: string, extra: { code?: string; error?: string } = {}) {
    text = text.trim();
    if (!text || busy) return false;
    const before = msgs, history: ChatMessage[] = [...msgs, { role: "user", text }];
    let reply = "", ok = true;
    setError(""); setBusy(true); setMsgs([...history, { role: "tutor", text: "" }]);
    abort.current = new AbortController();
    try {
      await askStation(id, { mode, ...extra, messages: history }, (ev: ChatEvent) => {
        if (ev.text) { reply += ev.text; setMsgs([...history, { role: "tutor", text: reply }]); }
        if (ev.left != null) onLeft(ev.left);
        if (ev.error) { ok = false; setError(ev.error); if (ev.discard || !reply) setMsgs(before); }
      }, abort.current.signal);
    } catch (e) {
      ok = false;
      if ((e as Error).name !== "AbortError") { setError("Pip couldn't be reached. Check your connection and try again."); setMsgs(before); }
    }
    setBusy(false);
    return ok;
  }
  const clear = () => { abort.current?.abort(); setMsgs([]); setError(""); };
  return { msgs, busy, error, send, clear };
}
