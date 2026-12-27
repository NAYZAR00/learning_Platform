import { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { CloseButton } from "../academy/kit.jsx";
import { Icon } from "../academy/icons.jsx";
import { BadgeIcon, Bar } from "../academy/ui.jsx";
import { Link } from "../router.jsx";
import type { Earned, Me, PracticeMission } from "../station/types";
import { ChestArt } from "./RewardChest";

export interface Reward { title: string; xp: number; chest?: boolean; earned?: Earned; me: Me; mission?: PracticeMission; unlocked?: PracticeMission[] }

// Counts up to the XP that was earned.
function Gain({ xp }: { xp: number }) {
  const [n, setN] = useState(() => (matchMedia("(prefers-reduced-motion: reduce)").matches ? xp : 0));
  useEffect(() => {
    if (n === xp) return;
    let frame = 0;
    const start = performance.now();
    const tick = (now: number) => { const t = Math.min(1, (now - start) / 900); setN(Math.round(xp * (1 - (1 - t) ** 3))); if (t < 1) frame = requestAnimationFrame(tick); };
    frame = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(frame);
  }, []);
  return <><span aria-hidden="true" className="tabular-nums">+{n} XP</span><span className="sr-only">+{xp} XP</span></>;
}

// The reward notice after a challenge or a chest. It leaves by itself, unless
// the learner is reading it.
export function XPNotification({ reward, onClose }: { reward: Reward; onClose: () => void }) {
  const { title, xp, chest, earned, me, mission: m, unlocked } = reward;
  const [held, setHeld] = useState(false), close = useRef(onClose);
  close.current = onClose;
  useEffect(() => {
    if (held) return;
    const t = setTimeout(() => close.current(), 9000);
    return () => clearTimeout(t);
  }, [held]);
  const ready = !chest && m?.chest === "ready";
  return createPortal(
    <div className="academy reward-layer">
      <div className="reward night" role="status" onPointerEnter={() => setHeld(true)} onPointerLeave={() => setHeld(false)} onFocus={() => setHeld(true)} onBlur={() => setHeld(false)}>
        <div className="reward-rays" aria-hidden="true">{Array.from({ length: 12 }, (_, i) => <i key={i} style={{ "--a": `${i * 30}deg`, "--c": ["#39D9FF", "#C6A6FF", "#FFC857"][i % 3] } as React.CSSProperties} />)}</div>
        {chest || ready ? <ChestArt state={chest ? "open" : "ready"} size={92} /> : <span className="reward-bolt" aria-hidden="true"><Icon name="bolt" size={34} /></span>}
        <div className="min-w-0 flex-1 pr-8">
          <p className="font-medium">{title}</p>
          <p className="font-display text-[28px] leading-tight font-semibold text-[#FFD98A]"><Gain xp={xp} /></p>
          <div className="mt-2 flex items-center gap-2 text-sm"><span className="shrink-0">Level {me.level}</span><Bar value={me.xp - me.levelStart} max={me.levelNext - me.levelStart} color="bg-primary" label={`XP to level ${me.level + 1}`} /></div>
          <ul className="mt-2 flex flex-col gap-1.5 text-[15px]">
            {earned?.levelUp ? <li className="font-semibold text-[#8EF3FF]">You reached level {me.level}!</li> : null}
            {earned?.badges?.map((b) => <li key={b.id} className="flex items-center gap-2"><BadgeIcon badge={b} size={28} /><span>New badge: {b.title}</span></li>)}
            {!chest && m && !ready && <li>{m.title}: {m.solved} of {m.total} solved</li>}
            {ready && m && <li>Mission complete. <Link to={`/practice?topic=${m.id}`} className="link" onClick={onClose}>Open your treasure chest</Link></li>}
            {unlocked?.map((u) => <li key={u.id}>New mission open: <Link to={`/practice?topic=${u.id}`} className="link" onClick={onClose}>{u.title}</Link></li>)}
          </ul>
        </div>
        <div className="absolute top-1.5 right-1.5"><CloseButton onClick={onClose} /></div>
      </div>
    </div>, document.body);
}
