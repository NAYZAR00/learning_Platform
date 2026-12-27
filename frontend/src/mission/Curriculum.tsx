import { useEffect, useRef } from "react";
import { Link } from "../router.jsx";
import { Icon } from "../academy/icons.jsx";
import { Bar } from "../academy/ui.jsx";

export interface Entry { id: string; title: string; to: string; state: "done" | "here" | "open" | "locked"; done?: boolean; icon?: string; note?: string }
export interface Group { id: string; title: string; done: number; open: boolean; items: Entry[] }

// The missions around this one, with what is done and what is still locked.
export default function Curriculum({ title, to, done, total, groups }: { title: string; to: string; done: number; total: number; groups: Group[] }) {
  const here = useRef<HTMLLIElement>(null);
  useEffect(() => { here.current?.scrollIntoView({ block: "center" }); }, []);
  return (
    <div className="flex flex-col gap-3">
      <div className="px-2">
        <Link to={to} className="font-display font-semibold hover:underline">{title}</Link>
        <div className="mt-2 flex items-center gap-3"><Bar value={done} max={total} label="Course progress" /><span className="shrink-0 text-sm text-mute tabular-nums">{done}/{total}</span></div>
      </div>
      {groups.map((g) => (
        <details key={g.id} open={g.open} className="mission-group">
          <summary><span className="min-w-0 flex-1">{g.title}</span><span className="text-sm text-mute tabular-nums">{g.done}/{g.items.length}</span><Icon name="chevron" size={16} /></summary>
          <ol>
            {g.items.map((x) => {
              const row = (
                <>
                  <span className={`mission-dot is-${x.state}`}><Icon name={x.state === "done" || x.done ? "check" : x.state === "locked" ? "lock" : x.icon ?? "star"} size={14} strokeWidth={x.state === "done" || x.done ? 3 : 2} /></span>
                  <span className="min-w-0 flex-1"><span className="block leading-snug">{x.title}</span>{x.note && <span className="block text-sm text-mute">{x.note}</span>}</span>
                  {(x.state === "done" || x.done || x.state === "locked") && <span className="sr-only">{x.state === "locked" ? "Locked" : "Done"}</span>}
                </>
              );
              return <li key={x.id} ref={x.state === "here" ? here : undefined}>{x.state === "locked" ? <span className="mission-row is-locked">{row}</span> : <Link to={x.to} className="mission-row" aria-current={x.state === "here" ? "page" : undefined}>{row}</Link>}</li>;
            })}
          </ol>
        </details>
      ))}
    </div>
  );
}
