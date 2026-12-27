import { useState } from "react";
import { motion } from "framer-motion";
import { Icon } from "../academy/icons.jsx";
import type { Practice, PracticeMission } from "../station/types";
import { DIFF } from "./DifficultyBadge.jsx";

export type MissionStatus = "all" | PracticeMission["status"];
export interface Fine { q: string; topic: string; diff: string; kind: string }
export const NO_FINE: Fine = { q: "", topic: "all", diff: "all", kind: "all" };
export const isFine = (f: Fine) => !!f.q.trim() || f.topic !== "all" || f.diff !== "all" || f.kind !== "all";

const TABS: [MissionStatus, string][] = [["all", "All Missions"], ["new", "Not Started"], ["started", "In Progress"], ["done", "Completed"]];

export function MissionFilters({ data, status, onStatus, fine, onFine }: { data: Practice; status: MissionStatus; onStatus: (s: MissionStatus) => void; fine: Fine; onFine: (f: Fine) => void }) {
  const [more, setMore] = useState(false), open = more || fine.topic !== "all" || fine.diff !== "all" || fine.kind !== "all";
  const count = (s: MissionStatus) => (s === "all" ? data.missions.length : data.missions.filter((m) => m.status === s).length);
  const select = (label: string, key: "topic" | "diff" | "kind", options: [string, string][]) => (
    <label className="min-w-0"><span className="sr-only">{label}</span>
      <select value={fine[key]} onChange={(e) => onFine({ ...fine, [key]: e.target.value })} className="field w-full">{options.map(([v, text]) => <option key={v} value={v}>{text}</option>)}</select>
    </label>
  );
  return (
    <div className="mt-8 mb-6" role="search" aria-label="Find a mission">
      <div className="flex flex-wrap items-center gap-3">
        <div className="quest-tabs" role="group" aria-label="Mission status">
          {TABS.map(([s, label]) => (
            <button key={s} type="button" aria-pressed={status === s} onClick={() => onStatus(s)}>
              {status === s && <motion.i layoutId="quest-tab" className="quest-tab-on" transition={{ type: "spring", stiffness: 420, damping: 36 }} />}
              <span>{label}</span><span className="quest-n tabular-nums">{count(s)}</span>
            </button>
          ))}
        </div>
        <div className="flex min-w-0 flex-[1_1_330px] gap-2 xl:ml-auto xl:max-w-[420px]">
          <label className="relative min-w-0 flex-1">
            <span className="sr-only">Search challenges</span>
            <Icon name="search" size={20} className="pointer-events-none absolute top-3 left-3 text-mute" />
            <input type="search" value={fine.q} onChange={(e) => onFine({ ...fine, q: e.target.value })} placeholder="Search challenges" className="field w-full pl-10" />
          </label>
          <button type="button" className="btn btn-white px-4" aria-expanded={open} aria-controls="quest-more" onClick={() => { if (open) { onFine({ ...fine, topic: "all", diff: "all", kind: "all" }); setMore(false); } else setMore(true); }}>{open ? "Fewer filters" : "More filters"}</button>
        </div>
      </div>
      {open && (
        <div id="quest-more" className="mt-3 grid gap-2 sm:grid-cols-3">
          {select("Topic", "topic", [["all", "All topics"], ...data.categories.map((c): [string, string] => [c.id, c.title])])}
          {select("Difficulty", "diff", [["all", "Any difficulty"], ...Object.entries(DIFF).map(([d, x]): [string, string] => [d, x.label])])}
          {select("Exercise type", "kind", [["all", "All types"], ...Object.entries(data.kinds)])}
        </div>
      )}
    </div>
  );
}
