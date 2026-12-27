import { useEffect, useRef, useState } from "react";
import { TOPIC_ICON } from "../academy/Practice.jsx";
import { Icon } from "../academy/icons.jsx";
import { Link } from "../router.jsx";
import IslandArt from "../station/IslandArt";
import { Meter } from "../station/ui";
import type { Practice, PracticeItem, PracticeMission } from "../station/types";
import { ChallengeItem } from "./ChallengeItem";
import { RewardChest } from "./RewardChest";
import { useShot } from "./useShot";

const ICON = TOPIC_ICON as Record<string, string>;
const TINT: Record<string, string> = {
  fundamentals: "#42D99A", types: "#FF7DB8", conditionals: "#FFC857", loops: "#39D9FF", collections: "#5C9DFF", functions: "#A986FF",
  oop: "#FF9A5C", algorithms: "#7FA6FF", math: "#C6A6FF", data: "#39D9FF", ml: "#FF9AC4", ai: "#A98BFF",
};

function Art({ m }: { m: PracticeMission }) {
  const box = useRef<HTMLDivElement>(null), [near, setNear] = useState(false);
  useEffect(() => {
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { setNear(true); io.disconnect(); } }, { rootMargin: "500px" });
    io.observe(box.current!);
    return () => io.disconnect();
  }, []);
  const shot = useShot(`${m.id}:${m.locked}`, (s) => s.missionShot(m.id, m.locked), near);
  return (
    <div ref={box} className="quest-art" aria-hidden="true">
      {shot && <img src={shot} alt="" />}
      {shot === "" && <IslandArt id={m.id} icon={ICON[m.id] || "code"} tint={TINT[m.id]} locked={m.locked} className="absolute inset-0" />}
    </div>
  );
}

const STATE = { new: "Not started", started: "In progress", done: "Completed" };

export function MissionCard({ m, list, data, busy, onOpen }: { m: PracticeMission; list: PracticeItem[]; data: Practice; busy: boolean; onOpen: () => void }) {
  const statuses = data.stats.statuses;
  return (
    <li className={`quest is-${m.status} ${m.locked ? "is-locked" : ""}`} style={{ "--tint": TINT[m.id] || "#A986FF" } as React.CSSProperties}>
      <section aria-labelledby={`q-${m.id}`} className="flex h-full flex-col">
        <div className="relative">
          <Art key={`${m.id}${m.locked}`} m={m} />
          <span className="quest-icon"><Icon name={m.locked ? "lock" : ICON[m.id] || "code"} size={22} /></span>
          <span className="quest-count tabular-nums"><span className="sr-only">Solved: </span>{m.solved}/{m.total}</span>
        </div>
        <div className="flex flex-1 flex-col px-5 pb-5">
          <h3 id={`q-${m.id}`} className="text-[20px] leading-snug">{m.title}</h3>
          <p className="mt-1 text-mute">{m.text}</p>
          {m.locked && m.needs && (
            <div className="quest-need">
              <p className="font-semibold">Locked mission</p>
              <p className="mt-0.5 text-[15px]">Solve {m.needs.count} challenges in <Link to={`/practice?topic=${m.needs.id}`} className="link">{m.needs.title}</Link> to open it. You have {m.needs.have} of {m.needs.count}.</p>
              <p className="mt-1 text-[15px] text-mute">Reaching "{m.needs.stageTitle}" on the <Link to="/path" className="link">learning path</Link> opens it too.</p>
            </div>
          )}
          <ul className="mt-3 -mx-2 flex flex-1 flex-col gap-1">
            {list.map((c) => <ChallengeItem key={c.id} c={c} kind={data.kinds[c.kind]} status={statuses[c.id]?.status} locked={m.locked} />)}
          </ul>
          <div className="mt-4 border-t border-line pt-4">
            <div className="mb-1.5 flex justify-between gap-3 text-[15px]"><span className="font-medium">{m.locked ? "Locked" : STATE[m.status]}</span><span className="text-mute tabular-nums">{Math.round((m.solved / m.total) * 100)}%</span></div>
            <Meter value={m.solved} max={m.total} color={m.status === "done" ? "var(--color-green)" : "linear-gradient(90deg, #7A4BF0, #39B8FF)"} label={`${m.title}: ${m.solved} of ${m.total} solved`} />
            <RewardChest m={m} busy={busy} onOpen={onOpen} />
          </div>
        </div>
      </section>
    </li>
  );
}
