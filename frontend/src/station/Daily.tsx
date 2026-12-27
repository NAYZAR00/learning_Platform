import { ChevronRight } from "lucide-react";
import { Link } from "../router.jsx";
import { Skeleton } from "../academy/kit.jsx";
import type { Me, Practice } from "./types";

const LEVEL = { easy: "Easy", medium: "Medium", hard: "Hard" };

// A different coding challenge each day.
export function Daily({ me, practice, brief = false }: { me: Me; practice: Practice | null; brief?: boolean }) {
  if (!practice) return <div className="card"><Skeleton shape="lines">Loading the challenge…</Skeleton></div>;
  const day = Math.floor(Date.parse(me.today) / 864e5), locked = practice.missions.filter((m) => m.locked).map((m) => m.id);
  // On a day whose challenge is in a locked mission, the next open one is used.
  const at = (offset: number) => {
    const list = practice.challenges, i = ((day + offset) * 7) % list.length;
    return [...list.slice(i), ...list.slice(0, i)].find((c) => !locked.includes(c.category)) || list[i];
  };
  const c = at(0), solved = practice.stats.statuses[c.id]?.status === "solved";
  return (
    <section className="card" aria-labelledby="dayc-h">
      <h3 id="dayc-h" className="card-title">Today's coding challenge</h3>
      <p className="mt-2 font-semibold">{c.title}</p>
      <p className="text-[15px] text-mute">{practice.categories.find((x) => x.id === c.category)?.title}, {LEVEL[c.difficulty]}</p>
      <p className="mt-3">{solved ? "You solved this one. Come back tomorrow for a new challenge." : `Write the code, run it safely, and pass the tests to earn ${c.xp} XP.`}</p>
      <Link to={`/practice/c/${c.id}`} className="btn btn-white mt-4">{solved ? "Open it again" : "Start the challenge"}</Link>
      {!brief && <><h4 className="mt-6 mb-2 text-[15px] text-mute">Earlier this week</h4>
      <ul className="divide-y divide-line border-t border-line">
        {[-1, -2, -3].map((o) => {
          const e = at(o);
          return (
            <li key={o}>
              <Link to={`/practice/c/${e.id}`} className="flex min-h-12 items-center gap-3 hover:text-blue-ink">
                <span className="min-w-0 flex-1 truncate">{e.title}</span>
                <span className="text-[15px] text-mute">{LEVEL[e.difficulty]}</span>
                {practice.stats.statuses[e.id]?.status === "solved" ? <span className="text-[15px] text-green-ink">Solved</span> : <ChevronRight size={18} className="text-mute" aria-hidden="true" />}
              </Link>
            </li>
          );
        })}
      </ul></>}
    </section>
  );
}
