import { useEffect, useRef, useState } from "react";
import { api } from "../api.js";
import { glide } from "./kit.jsx";

const store = {
  get: (k, d) => { try { const v = localStorage.getItem(k); return v == null ? d : v; } catch { return d; } },
  set: (k, v) => { try { localStorage.setItem(k, v); } catch {} },
  del: (k) => { try { localStorage.removeItem(k); } catch {} },
};

// One coding challenge, course task or project: its text, the learner's code
// (kept in this browser), hints opened so far, and runs in the sandbox.
export function useChallenge(id, cid, setMe, onRun) {
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);
  const [code, setCode] = useState("");
  const [hints, setHintCount] = useState(() => Number(store.get(`practice-hints:${cid}`, 0)));
  const [busy, setBusy] = useState(null); // "run" | "submit"
  const [result, setResult] = useState(null);
  const [reward, setReward] = useState(null);
  const codeKey = `practice-code:${cid}`;
  const resultRef = useRef(null);

  const load = () => {
    setError(null);
    api.practiceChallenge(id, cid).then((d) => {
      setData(d);
      setCode(store.get(codeKey, d.challenge.starter ?? ""));
    }).catch(setError);
  };
  useEffect(load, [id, cid]);
  useEffect(() => { if (data) store.set(codeKey, code); }, [code]);
  const setHints = (n) => { setHintCount(n); store.set(`practice-hints:${cid}`, n); };
  const reset = () => { setCode(data.challenge.starter ?? ""); store.del(codeKey); };

  async function run(submit) {
    if (busy || !code.trim()) return;
    setBusy(submit ? "submit" : "run");
    setResult(null);
    try {
      const r = await api.practiceRun(id, cid, code, submit);
      setResult(r);
      if (r.summary) setMe(r.summary);
      if (r.practice?.solvedNow) setReward({ title: "Challenge solved", xp: r.practice.xp, earned: r.earned, me: r.summary, mission: r.mission, unlocked: r.unlocked });
      if (r.practice?.solvedNow || (submit && r.ok)) {
        setData((d) => ({ ...d, status: { ...(d.status || {}), status: "solved" } }));
      } else if (!data.status) {
        setData((d) => ({ ...d, status: { status: "attempted" } }));
      }
      onRun?.(r);
    } catch (e) {
      setResult({ failed: e.message });
    } finally {
      setBusy(null);
      requestAnimationFrame(() => resultRef.current?.scrollIntoView({ block: "nearest", behavior: glide() }));
    }
  }
  return { data, error, load, code, setCode, reset, hints, setHints, busy, run, result, resultRef, reward, setReward };
}
