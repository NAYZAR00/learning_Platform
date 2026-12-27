import type { ReactNode } from "react";
import { Icon } from "../academy/icons.jsx";
import { inline } from "../academy/code.jsx";
import IslandArt from "../station/IslandArt";

export interface Goal { text: string; done: boolean; go?: () => void }

interface Props {
  world: string; icon: string; tint?: string; where: string; title: string; text: string;
  goals: Goal[]; rewards: { icon: string; text: string }[]; note?: ReactNode;
}

// How a mission opens: what it is about, what to do, and what it earns.
export default function Briefing({ world, icon, tint, where, title, text, goals, rewards, note }: Props) {
  return (
    <header className="mission-brief night">
      <IslandArt id={world} icon={icon} tint={tint} className="mission-art" />
      <div className="mission-brief-text">
        <p className="text-[15px] text-[#C2CBE6]">{where}</p>
        <h1 className="mt-1 text-[28px] leading-tight sm:text-[34px]">{title}</h1>
        <p className="mt-3 max-w-[60ch] text-[17px] text-[#E3E8FA]">{inline(text)}</p>
        {note}
      </div>
      <div className="mission-brief-lists">
        <section aria-labelledby="goals-h">
          <h2 id="goals-h" className="text-[17px]">Objectives</h2>
          <ol className="mt-2 flex flex-col">
            {goals.map((g, i) => {
              const row = <><span className={`mission-tick ${g.done ? "is-on" : ""}`}>{g.done ? <Icon name="check" size={14} strokeWidth={3} /> : i + 1}</span><span className="min-w-0">{inline(g.text)}</span>{g.done && <span className="sr-only">Done</span>}</>;
              return <li key={i}>{g.go ? <button type="button" className="mission-goal" onClick={g.go}>{row}</button> : <span className="mission-goal">{row}</span>}</li>;
            })}
          </ol>
        </section>
        <section aria-labelledby="rewards-h">
          <h2 id="rewards-h" className="text-[17px]">Rewards</h2>
          <ul className="mt-2 flex flex-col">{rewards.map((r, i) => <li key={i} className="mission-goal"><Icon name={r.icon} size={20} className="shrink-0 text-[#FFD98A]" /><span>{r.text}</span></li>)}</ul>
        </section>
      </div>
    </header>
  );
}
