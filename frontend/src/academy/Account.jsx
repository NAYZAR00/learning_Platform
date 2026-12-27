import { useState } from "react";
import { api, becomeGuest, becomeLearner } from "../api.js";
import { Icon } from "./icons.jsx";
import { Mascot } from "./brand.jsx";
import { Notice, PageHeader, toast } from "./kit.jsx";
import { signOut } from "./TopMenus.jsx";

const say = (e) => e.message.charAt(0).toUpperCase() + e.message.slice(1) + (/[.!?]$/.test(e.message) ? "" : ".");

function Password({ id, label, value, onChange, fresh, help }) {
  const [show, setShow] = useState(false);
  return (
    <div>
      <label htmlFor={id} className="font-medium">{label}</label>
      <div className="relative mt-1.5">
        <input id={id} className="field w-full pr-20" type={show ? "text" : "password"} value={value} onChange={(e) => onChange(e.target.value)} required
          minLength={fresh ? 8 : undefined} maxLength={128} autoComplete={fresh ? "new-password" : "current-password"} aria-describedby={help && `${id}-help`} />
        <button type="button" className="absolute inset-y-0 right-1 px-3 text-[15px] text-blue-ink" aria-pressed={show} onClick={() => setShow(!show)}>{show ? "Hide" : "Show"}</button>
      </div>
      {help && <p id={`${id}-help`} className="mt-1.5 text-[15px] text-mute">{help}</p>}
    </div>
  );
}

// Sign in, or put an account on the progress in this browser.
export function SignIn({ id, start = "up", hasProgress }) {
  const [mode, setMode] = useState(start); // "up" or "in"
  const [name, setName] = useState("");
  const [pw, setPw] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const up = mode === "up";
  async function submit(e) {
    e.preventDefault();
    setBusy(true); setError("");
    try {
      const r = up ? await api.signUp(id, name, pw) : await api.signIn(name, pw);
      becomeLearner(r.learner);
      location.assign("/");
    } catch (err) { setError(say(err)); setBusy(false); }
  }
  return (
    <div className="card p-6 sm:p-7">
      <div className="lang-switch mb-6 !flex *:flex-1" role="group" aria-label="Account">
        <button type="button" aria-pressed={up} onClick={() => { setMode("up"); setError(""); }}>Create an account</button>
        <button type="button" aria-pressed={!up} onClick={() => { setMode("in"); setError(""); }}>Sign in</button>
      </div>
      <form className="flex flex-col gap-5" onSubmit={submit}>
        <div>
          <label htmlFor="acc-name" className="font-medium">Username</label>
          <input id="acc-name" className="field mt-1.5 w-full" value={name} onChange={(e) => setName(e.target.value)} required minLength={3} maxLength={24} autoComplete="username" autoCapitalize="none" spellCheck={false} aria-describedby={up ? "acc-name-help" : undefined} />
          {up && <p id="acc-name-help" className="mt-1.5 text-[15px] text-mute">Other learners never see it. Letters, numbers, dots, dashes and underscores.</p>}
        </div>
        <Password id="acc-pw" label="Password" value={pw} onChange={setPw} fresh={up} help={up ? "At least 8 characters. Keep it in your password manager: it can't be reset yet." : undefined} />
        {error && <Notice tone="red" role="alert">{error}</Notice>}
        <button className="btn btn-primary min-h-12" disabled={busy}>{busy ? "One moment…" : up ? "Create an account" : "Sign in"}</button>
      </form>
      <p className="mt-5 text-[15px] text-mute">
        {up ? "Your progress in this browser moves into the account." : hasProgress ? "This browser's guest progress stays here and comes back when you sign out." : "Your lessons, XP and projects open as you left them."}
      </p>
    </div>
  );
}

export default function Account({ id, me, account }) {
  const [now, setNow] = useState("");
  const [next, setNext] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  if (!account) {
    return (
      <div className="mx-auto max-w-[480px]">
        <PageHeader title="Your account">An account keeps your progress safe and opens it on any device. You can also go on learning as a guest.</PageHeader>
        <SignIn id={id} hasProgress={me.xp > 0} />
      </div>
    );
  }
  async function change(e) {
    e.preventDefault();
    setBusy(true); setError("");
    try {
      await api.changePassword(now, next);
      setNow(""); setNext("");
      toast("Password changed");
    } catch (err) { setError(say(err)); } finally { setBusy(false); }
  }
  return (
    <div className="mx-auto max-w-[560px]">
      <PageHeader title="Your account">Signed in as <b className="font-semibold text-ink" translate="no">{account.username}</b></PageHeader>
      <form className="card flex flex-col gap-5" onSubmit={change}>
        <div><h2 className="card-title">Change your password</h2><p className="mt-1 text-mute">Your other devices will be signed out.</p></div>
        <input type="text" className="hidden" name="username" autoComplete="username" value={account.username} readOnly tabIndex={-1} aria-hidden="true" />
        <Password id="pw-now" label="Current password" value={now} onChange={setNow} />
        <Password id="pw-next" label="New password" value={next} onChange={setNext} fresh help="At least 8 characters." />
        {error && <Notice tone="red" role="alert">{error}</Notice>}
        <button className="btn btn-primary self-start" disabled={busy || !now || !next}>{busy ? "Saving…" : "Change password"}</button>
      </form>
      <button type="button" className="btn btn-white mt-6" onClick={signOut}><Icon name="logout" size={20} />Sign out</button>
    </div>
  );
}

// The progress in this browser belongs to an account that is signed out.
export function SignInAgain({ id }) {
  return (
    <div className="academy grid min-h-screen place-items-center p-4">
      <div className="w-full max-w-[460px]">
        <div className="mb-5 flex flex-col items-center gap-2 text-center"><Mascot size={104} /><h1 className="text-2xl">Welcome back</h1><p className="text-mute">Sign in to open your progress.</p></div>
        <SignIn id={id} start="in" />
        <button type="button" className="btn btn-ghost mt-3 w-full" onClick={() => { becomeGuest(); location.assign("/"); }}>Continue as a guest</button>
      </div>
    </div>
  );
}
