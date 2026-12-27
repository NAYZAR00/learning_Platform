import { StatusIcon } from "../academy/Practice.jsx";
import { Icon } from "../academy/icons.jsx";
import { Link } from "../router.jsx";
import type { PracticeItem } from "../station/types";
import { DifficultyBadge } from "./DifficultyBadge.jsx";

// One challenge of a mission. The whole row opens it.
export function ChallengeItem({ c, kind, status, locked }: { c: PracticeItem; kind: string; status?: string; locked: boolean }) {
  const body = (
    <>
      {locked ? <span className="grid size-[26px] shrink-0 place-items-center text-mute"><Icon name="lock" size={18} title="Locked" /></span> : <StatusIcon status={status} size={26} />}
      <span className="min-w-0 flex-1">
        <span className="block leading-snug font-medium">{c.title}</span>
        <span className="block text-sm text-mute">{kind}</span>
      </span>
      <span className="flex shrink-0 flex-col items-end gap-0.5">
        <DifficultyBadge d={c.difficulty} />
        <span className={`text-sm tabular-nums ${status === "solved" ? "text-green-ink" : "text-mute"}`}>+{c.xp} XP</span>
      </span>
    </>
  );
  return <li>{locked ? <span className="quest-row">{body}</span> : <Link to={`/practice/c/${c.id}`} className={`quest-row ${status === "solved" ? "is-solved" : ""}`}>{body}</Link>}</li>;
}
