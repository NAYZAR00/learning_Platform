import { useState } from "react";
import { api } from "../api.js";
import { navigate } from "../router.jsx";
import { LangSwitch } from "../i18n/ui.jsx";
import { Icon } from "./icons.jsx";
import { Mascot } from "./brand.jsx";
import { Dialog, toast } from "./kit.jsx";
import { GOALS } from "./ui.jsx";

const KEY = "academy-welcome";
const seen = () => { try { return !!localStorage.getItem(KEY); } catch { return true; } };

const STARTS = [
  { to: "first", icon: "sprout", title: "I'm new to programming", text: "Begin with a five-minute lesson." },
  { to: "/course", icon: "book", title: "I want the full course", text: "Sixteen modules, from the first line to certificates." },
  { to: "/practice", icon: "code", title: "I already know some Python", text: "Go straight to writing code." },
];

// Greets a learner with no XP, once: how much a day, and where to begin.
export default function Welcome({ id, me, refresh }) {
  const [open, setOpen] = useState(() => me.xp === 0 && !seen());
  const [goal, setGoal] = useState(me.dailyGoal.target);
  if (!open) return null;

  function finish(to) {
    try { localStorage.setItem(KEY, "1"); } catch { /* it will greet again next time */ }
    setOpen(false);
    if (goal !== me.dailyGoal.target) api.settings(id, { dailyGoal: goal }).then(refresh).catch((e) => toast(`Not saved: ${e.message}`, "red"));
    if (to) navigate(to === "first" ? `/lesson/${me.current}` : to);
  }

  return (
    <Dialog onClose={() => finish()} labelledby="welcome-h">
      <div className="p-6">
        <div className="flex items-start justify-between gap-4"><Mascot size={84} /><LangSwitch /></div>
        <h2 id="welcome-h" className="mt-3 text-2xl">Welcome to Python Academy</h2>
        <p className="mt-1 text-mute">I'm Pip, and I'll help you learn Python. Two quick questions first.</p>

        <fieldset className="mt-6">
          <legend className="font-semibold">How much do you want to do each day?</legend>
          <div className="mt-2 grid grid-cols-2 gap-2 sm:grid-cols-4">
            {GOALS.map((g) => (
              <label key={g.xp} className={`rounded-xl border px-3 py-2 text-center has-focus-visible:outline-3 has-focus-visible:outline-blue ${goal === g.xp ? "border-primary bg-blue-soft text-blue-ink" : "border-locked-dark hover:bg-page"}`}>
                <input type="radio" name="welcome-goal" className="sr-only" checked={goal === g.xp} onChange={() => setGoal(g.xp)} />
                <span className="block font-medium">{g.label}</span><span className="block text-sm">{g.xp} XP</span>
              </label>
            ))}
          </div>
          <p className="mt-2 text-sm text-mute">One short lesson earns up to 50 XP. You can change this in Settings.</p>
        </fieldset>

        <h3 className="mt-6 font-semibold" style={{ fontFamily: "inherit" }}>Where do you want to begin?</h3>
        <ul className="mt-2 flex flex-col gap-2">
          {STARTS.map((s, i) => (
            <li key={s.to}>
              <button type="button" onClick={() => finish(s.to)} data-focus={i === 0 ? "" : undefined}
                className="flex w-full items-center gap-3 rounded-xl border border-line px-4 py-3 text-left transition-colors hover:border-primary hover:bg-blue-soft">
                <Icon name={s.icon} size={24} className="shrink-0 text-primary" />
                <span className="flex-1"><span className="block font-semibold">{s.title}</span><span className="block text-[15px] text-mute">{s.text}</span></span>
                <Icon name="chevron" size={18} className="shrink-0 text-mute" />
              </button>
            </li>
          ))}
        </ul>
        <button type="button" className="btn btn-ghost mt-3 w-full" onClick={() => finish()}>Look around first</button>
      </div>
    </Dialog>
  );
}
