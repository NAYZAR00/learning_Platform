import { useState } from "react";
import { Link } from "../router.jsx";
import { Icon } from "../academy/icons.jsx";
import { Mascot } from "../academy/brand.jsx";
import { useAnnounced } from "../academy/seen.js";
import { BadgeIcon } from "../academy/ui.jsx";
import { locale } from "../i18n/index.js";

// What a finished mission earned.
export function Rewards({ lesson, result, total, next, onReview }) {
  const e = result.earned;
  useAnnounced(e);
  const acc = total ? Math.round((result.correct / total) * 100) : 100;
  const time = `${Math.floor(result.seconds / 60)}:${String(result.seconds % 60).padStart(2, "0")}`;
  const perfect = acc === 100;
  return (
    <div className="relative flex min-h-full flex-col items-center overflow-hidden px-4 pt-8 pb-10 text-center">
      <Confetti />
      <Mascot size={150} mood="happy" className="animate-pop" />
      <h1 className="mt-3 text-3xl font-bold text-yellow-ink">{lesson.kind === "checkpoint" ? "Checkpoint cleared!" : perfect ? "Perfect mission!" : "Mission complete!"}</h1>
      {e.levelUp && <p className="mt-1 text-lg font-semibold text-blue-ink">Level up! You're now level {result.summary.level}.</p>}
      <div className="mt-6 grid w-full max-w-md grid-cols-3 gap-3">
        <Stat label="Total XP" value={`+${e.xp}`} color="border-yellow bg-yellow" icon="bolt" />
        <Stat label={perfect ? "Amazing" : "Right first time"} value={`${acc}%`} color="border-green bg-green" icon="target" />
        <Stat label="Time" value={time} color="border-blue bg-blue" icon="calendar" />
      </div>
      <ul className="mt-6 flex w-full max-w-md flex-col gap-2 text-left">
        {e.streak > 0 && <Earned icon="flame" cls="text-orange">{e.streak}-day streak{e.freezesUsed ? ` (a streak freeze covered ${e.freezesUsed} missed day${e.freezesUsed > 1 ? "s" : ""})` : ""}</Earned>}
        {e.freezeEarned && <Earned icon="snow" cls="text-blue">You earned a streak freeze</Earned>}
        {e.weeklyGoal && <Earned icon="trophy" cls="text-yellow">Weekly goal reached: +50 XP</Earned>}
        {(e.missions || []).map((m) => <Earned key={m.id} icon="target" cls="text-red">Daily mission done: {m.title} (+{m.xp} XP)</Earned>)}
        {lesson.review && <Earned icon="heart" cls="text-red">Practice finished: you won back a heart</Earned>}
        {(e.badges || []).map((b) => (
          <li key={b.id} className="flex animate-pop items-center gap-3 rounded-xl border border-line bg-card p-3">
            <BadgeIcon badge={b} size={48} />
            <div><p className="font-bold">New badge: {b.title}</p><p className="text-sm font-normal text-mute">{b.description}</p></div>
          </li>
        ))}
      </ul>
      <div className="mt-8 flex flex-wrap justify-center gap-2">
        {next && !next.locked ? <Link to={next.to} className="btn btn-primary" autoFocus>Next mission: {next.title} <Icon name="chevron" size={18} strokeWidth={2.6} /></Link>
          : <Link to="/path" className="btn btn-primary" autoFocus>Back to the learning path</Link>}
        {lesson.kind !== "checkpoint" && <button type="button" className="btn btn-white" onClick={onReview}>Read the lesson again</button>}
      </div>
    </div>
  );
}

const Stat = ({ label, value, color, icon }) => (
  <div className={`animate-pop overflow-hidden rounded-xl border ${color}`}>
    <p className="py-1 text-xs font-bold text-on-color">{label}</p>
    <p className="flex items-center justify-center gap-1.5 bg-card py-3 text-xl font-bold">
      <Icon name={icon} size={20} className="text-mute" />{value}
    </p>
  </div>
);

const Earned = ({ icon, cls, children }) => (
  <li className="flex animate-rise items-center gap-3 rounded-xl border border-line bg-card p-3 font-medium">
    <Icon name={icon} size={26} className={`${cls} shrink-0`} />{children}
  </li>
);

const CONFETTI = ["green", "blue", "yellow", "orange", "red"].map((c) => `var(--color-${c})`);
function Confetti() {
  const [pieces] = useState(() => Array.from({ length: 60 }, (_, i) => ({
    left: Math.random() * 100, delay: Math.random() * 0.8, dur: 2.2 + Math.random() * 1.6,
    color: CONFETTI[i % CONFETTI.length], rot: Math.random() * 360, w: 6 + Math.random() * 6,
  })));
  return (
    <div className="pointer-events-none absolute inset-0" aria-hidden="true">
      {pieces.map((p, i) => (
        <span key={i} className="confetti absolute -top-4 rounded-sm"
          style={{ left: `${p.left}%`, width: p.w, height: p.w * 1.6, background: p.color, animationDelay: `${p.delay}s`, animationDuration: `${p.dur}s`, rotate: `${p.rot}deg` }} />
      ))}
    </div>
  );
}

// Practice and quiz wait while there are no hearts; the lesson stays open.
/** @param {{ hearts: { count: number, nextAt: string | null }, canPractise?: boolean }} props */
export function NoHearts({ hearts, canPractise = false }) {
  const next = hearts.nextAt ? new Date(hearts.nextAt).toLocaleTimeString(locale, { hour: "numeric", minute: "2-digit" }) : null;
  return (
    <div className="m-auto flex flex-col items-center gap-4 py-10 text-center">
      <div className="relative">
        <Icon name="heart" size={100} className="text-locked" />
        <span className="absolute inset-0 grid place-items-center text-3xl font-bold text-mute">0</span>
      </div>
      <h1 className="text-2xl font-bold">You're out of hearts</h1>
      <p className="max-w-md text-mute">
        Hearts refill one every 30 minutes{next && <>; the next one arrives at <b className="text-ink">{next}</b></>}.
        {canPractise && " Practising a lesson you've already finished costs no hearts and wins one back."}
      </p>
      <p className="max-w-md text-mute">Your place here is kept. You can read the lesson again while you wait.</p>
      <div className="flex flex-wrap justify-center gap-3">
        {canPractise && <Link to="/path" className="btn btn-primary">Practise a finished lesson</Link>}
        <Link to="/practice" className="btn btn-white">Try a coding challenge</Link>
      </div>
    </div>
  );
}
