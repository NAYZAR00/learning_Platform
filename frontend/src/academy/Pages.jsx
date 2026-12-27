import { useState } from "react";
import { api } from "../api.js";
import { Link } from "../router.jsx";
import { Notice, PageHeader, toast } from "./kit.jsx";
import { GOALS } from "./ui.jsx";
import { LangSwitch } from "../i18n/ui.jsx";
import { ThemePicker } from "../theme.jsx";

export const ANON = "Anonymous learner";

// ---------- Settings ----------

export function Settings({ id, me, refresh, account }) {
  const saved = { goal: me.dailyGoal.target, nick: me.name === ANON ? "" : me.name };
  const [goal, setGoal] = useState(saved.goal);
  const [nick, setNick] = useState(saved.nick);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const changed = goal !== saved.goal || nick.trim() !== saved.nick;

  async function save(e) {
    e.preventDefault();
    if (!changed) return;
    setBusy(true); setError("");
    try {
      await api.settings(id, { dailyGoal: goal, nickname: nick.trim() });
      await refresh();
      toast("Settings saved");
    } catch (err) { setError(err.message); } finally { setBusy(false); }
  }

  return (
    <div className="mx-auto max-w-[680px]">
      <PageHeader title="Settings" />
      <form className="flex flex-col gap-4" onSubmit={save}>
        <section className="card">
          <label htmlFor="nick" className="card-title block">Display name</label>
          <p id="nick-help" className="mt-1 text-mute">Shown on the leaderboards and your certificates. Leave it empty to stay anonymous.</p>
          <input id="nick" value={nick} onChange={(e) => setNick(e.target.value)} maxLength={24} placeholder="For example, Ada" aria-describedby="nick-help" autoComplete="nickname" className="field mt-3 w-full" />
        </section>
        <fieldset className="card min-w-0">
          <legend className="sr-only">Daily goal</legend>
          <h2 className="card-title">Daily goal</h2>
          <p className="mt-1 text-mute">How much XP you aim for each day. Your weekly goal is five times this.</p>
          <div className="mt-4 grid gap-2 sm:grid-cols-2">
            {GOALS.map((g) => (
              <label key={g.xp} className={`flex min-h-12 cursor-pointer items-center gap-3 rounded-xl border px-4 py-2 transition-colors ${goal === g.xp ? "border-primary bg-blue-soft text-blue-ink" : "border-line hover:bg-page"}`}>
                <input type="radio" name="goal" value={g.xp} checked={goal === g.xp} onChange={() => setGoal(g.xp)} className="size-5 accent-primary" />
                <span className="flex-1 font-medium">{g.label}</span><span className="tabular-nums">{g.xp} XP</span>
              </label>
            ))}
          </div>
        </fieldset>
        {error && <Notice tone="red" role="alert">Not saved: {error}</Notice>}
        {/* The save bar stays in view only while there is something to save. */}
        {changed && (
          <div className="sticky bottom-24 z-20 flex animate-rise items-center justify-between gap-3 rounded-2xl border border-line bg-card px-4 py-3 shadow-pop md:bottom-6">
            <span className="text-mute">You have unsaved changes</span>
            <span className="flex gap-2">
              <button type="button" className="btn btn-ghost" onClick={() => { setGoal(saved.goal); setNick(saved.nick); setError(""); }}>Undo</button>
              <button className="btn btn-primary" disabled={busy}>{busy ? "Saving…" : "Save changes"}</button>
            </span>
          </div>
        )}
      </form>
      <section className="card mt-4" aria-labelledby="lang-h">
        <h2 id="lang-h" className="card-title">Language</h2>
        <p className="mt-1 mb-4 text-mute">Changes the whole site, lessons included.</p>
        <LangSwitch />
      </section>
      <section className="card mt-4" aria-labelledby="theme-h">
        <h2 id="theme-h" className="card-title">Appearance</h2>
        <p className="mt-1 mb-4 text-mute">Light, dark, or whichever your device uses.</p>
        <ThemePicker />
      </section>
      <section className="card mt-4 flex flex-wrap items-center justify-between gap-4" aria-labelledby="acc-h">
        <div><h2 id="acc-h" className="card-title">Account</h2><p className="mt-1 text-mute">{account ? <>Signed in as <span translate="no">{account.username}</span></> : "Your progress is only in this browser. An account keeps it safe and opens it on other devices."}</p></div>
        <Link to="/account" className="btn btn-white">{account ? "Manage account" : "Sign in or create an account"}</Link>
      </section>
    </div>
  );
}
