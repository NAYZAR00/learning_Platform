import type { CSSProperties } from "react";
import { Icon } from "../academy/icons.jsx";
import { Bar } from "../academy/ui.jsx";
import { useShot } from "../practice/useShot";
import { Link } from "../router.jsx";
import IslandArt from "../station/IslandArt";
import type { CourseItem } from "./catalog";

const TINT = { python: "#42D99A", math: "#A98BFF", data: "#39D9FF", ai: "#FF9AC4" };
const HAS = { quizzes: ["star", "Quizzes"], challenges: ["code", "Coding exercises"], projects: ["cube", "Projects"], certificate: ["medal", "Certificates"] } as const;

export function CourseCard({ c }: { c: CourseItem }) {
  const { world, mission, icon } = c.art;
  const shot = useShot(c.id, (s) => (world ? s.worldShot(world, c.locked) : s.missionShot(mission!, false)));
  const hours = Math.max(1, Math.round(c.hours));
  return (
    <li className={`quest course ${c.status === "done" ? "is-done" : ""} ${c.locked ? "is-locked" : ""}`} style={{ "--tint": TINT[c.topic] } as CSSProperties}>
      <div className="quest-art" aria-hidden="true">
        {shot ? <img src={shot} alt="" /> : shot === "" ? <IslandArt id={world || ""} icon={icon} tint={world ? undefined : TINT[c.topic]} locked={c.locked} className="h-full w-full" /> : null}
        <span className="quest-icon"><Icon name={c.locked ? "lock" : c.status === "done" ? "check" : icon} size={21} /></span>
      </div>
      <div className="course-body">
        <h2 className="text-xl"><Link to={c.to} className="hover:text-blue-ink">{c.title}</Link></h2>
        <p className="mt-1 text-mute">{c.text}</p>
        <dl className="course-facts">
          <div><dt>Level</dt><dd>{c.level}</dd></div>
          <div><dt>Lessons</dt><dd className="tabular-nums">{c.lessons}</dd></div>
          <div><dt>Time</dt><dd>{hours === 1 ? "About 1 hour" : `About ${hours} hours`}</dd></div>
        </dl>
        <ul className="mt-3 flex flex-wrap gap-x-4 gap-y-1 text-[15px] text-mute" aria-label="What's inside">
          {c.has.map((h) => <li key={h} className="flex items-center gap-1.5"><Icon name={HAS[h][0]} size={16} className="text-primary" /><span>{HAS[h][1]}</span></li>)}
        </ul>
        <div className="mt-auto pt-5">
          {c.locked
            ? <p className="text-[15px] text-mute"><span>Finish first:</span> {c.needs.map((n, i) => <span key={n}>{i > 0 && ", "}<span>{n}</span></span>)}</p>
            : <div className="flex items-center gap-3">
                <Bar value={c.done} max={c.total} label="Lessons done" color={c.status === "done" ? "bg-green" : "bg-primary"} />
                <span className="shrink-0 text-[15px] text-mute">{c.status === "new" ? "Not started" : c.status === "done" ? "Finished" : <span className="tabular-nums">{Math.floor((c.done / c.total) * 100)}%</span>}</span>
              </div>}
          <div className="mt-4 flex flex-wrap gap-2">
            {!c.locked && c.status !== "done" && <Link to={c.go} className="btn btn-primary flex-1" aria-label={`${c.status === "new" ? "Start" : "Continue"}: ${c.title}`}>{c.status === "new" ? "Start" : "Continue"}</Link>}
            <Link to={c.to} className="btn btn-white flex-1" aria-label={`See the curriculum: ${c.title}`}>Curriculum</Link>
          </div>
        </div>
      </div>
    </li>
  );
}
