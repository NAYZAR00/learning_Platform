import { useState } from "react";
import { MotionConfig } from "framer-motion";
import { api } from "../api.js";
import { PageHeader, useLoad } from "../academy/kit.jsx";
import AssistantPanel, { TABS, type AssistantTab } from "./AssistantPanel";
import { SuggestionRow } from "./ui";
import { MODULES, type ModuleId } from "./modules";
import type { Insights, Me, Practice, PyCourse } from "./types";
import "./station.css";

// Pip on a page of its own. /pip?tab=quiz&topic=control opens a tab and topic.
export default function PipPage({ id, me }: { id: string; me: Me }) {
  const query = new URLSearchParams(location.search);
  const [py] = useLoad(() => api.pyCourse(id), [id]) as [PyCourse | null, unknown, unknown];
  const [practice] = useLoad(() => api.practice(id), [id, me.xp]) as [Practice | null, unknown, unknown];
  const [insights] = useLoad(() => api.insights(id), [id, me.xp]) as [Insights | null, unknown, unknown];
  const [tab, setTab] = useState<AssistantTab>(() => TABS.find((t) => t.id === query.get("tab"))?.id || "ask");
  // The home page leaves its question here. It is sent once the tutor is ready.
  const [first] = useState(() => { try { const q = sessionStorage.getItem("pip-question") || ""; sessionStorage.removeItem("pip-question"); return q; } catch { return ""; } });
  const topic = MODULES.find((m) => m.id === query.get("topic"))?.id || ("basics" as ModuleId);
  // Weak spots first, then what comes next, each only once.
  const next = insights ? [...insights.weak.slice(0, 2), ...insights.recommend].filter((s, i, all) => all.findIndex((x) => x.to === s.to) === i).slice(0, 4) : [];
  return (
    <MotionConfig reducedMotion="user">
      <div className="station mx-auto max-w-[760px]">
        <PageHeader title="AI tutor">Ask Pip about Python, homework or an error message. With homework you get hints, not answers.</PageHeader>
        <AssistantPanel id={id} me={me} py={py} practice={practice} module={topic} tab={tab} onTab={setTab} first={first} />
        {next.length > 0 && (
          <section className="mt-10" aria-labelledby="study-h">
            <h2 id="study-h" className="text-xl">What to study next</h2>
            <p className="mt-1 mb-4 text-mute">Chosen from your results so far.</p>
            <ul className="flex flex-col gap-2">{next.map((s) => <li key={s.to}><SuggestionRow s={s} /></li>)}</ul>
          </section>
        )}
      </div>
    </MotionConfig>
  );
}
