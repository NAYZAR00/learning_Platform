import { Component, lazy, Suspense, type ReactNode } from "react";
import { api } from "../api.js";
import { useLoad } from "../academy/kit.jsx";
import { Icon } from "../academy/icons.jsx";
import { fmt } from "../academy/ui.jsx";
import { Link } from "../router.jsx";
import IslandArt from "../station/IslandArt";
import { Meter } from "../station/ui";
import type { Me, Practice, PracticeItem } from "../station/types";
import { hasWebGL, useQuality } from "../station/useQuality";
import { ProgressOverview } from "./ProgressOverview";

const Quest = lazy(() => import("../station/scene/Quest"));

class Flat extends Component<{ children: ReactNode; instead: ReactNode }, { failed: boolean }> {
  state = { failed: false };
  static getDerivedStateFromError() { return { failed: true }; }
  render() { return this.state.failed ? this.props.instead : this.props.children; }
}

export function MissionHero({ id, me, data, next }: { id: string; me: Me; data: Practice; next?: PracticeItem }) {
  const look = useQuality(), flat = <IslandArt id="ai" icon="code" className="absolute inset-0" />;
  return (
    <section className="night quests" aria-labelledby="quests-h">
      <div className="quests-top">
        <div className="hero-scene" aria-hidden="true">{hasWebGL ? <Flat instead={flat}><Suspense fallback={null}><Quest {...look} /></Suspense></Flat> : flat}</div>
        <div className="quests-text">
          <h1 id="quests-h">Practice Missions</h1>
          <p>Sharpen your Python skills with hands-on challenges and earn XP, badges, and rewards.</p>
          <div className="mt-6 flex flex-wrap gap-3">
            {next && <Link to={`/practice/c/${next.id}`} className="btn btn-primary">{data.missions.find((m) => m.id === next.category)?.status === "started" ? "Continue" : "Start"}: {next.title}</Link>}
            <Link to="/practice/progress" className="btn hero-ghost">My progress</Link>
          </div>
        </div>
        <ProgressOverview data={data} />
      </div>
      <Hud id={id} me={me} data={data} />
    </section>
  );
}

// Level, streak, chests and place on the board.
function Hud({ id, me, data }: { id: string; me: Me; data: Practice }) {
  const [board] = useLoad(() => api.xpLeaderboard(id), [id, me.xp]) as [{ me?: { position: number } } | null, unknown, unknown];
  const chests = data.missions.filter((m) => m.chest === "open").length;
  return (
    <ul className="hud" aria-label="Your rewards">
      <li><Icon name="crown" size={24} className="text-[#C2B8FF]" />
        <div className="min-w-0 flex-1"><p className="font-semibold">Level {me.level}</p><Meter value={me.xp - me.levelStart} max={me.levelNext - me.levelStart} color="linear-gradient(90deg, #A06BFF, #39D9FF)" label={`XP to level ${me.level + 1}`} className="my-1" /><p className="text-sm text-mute">{fmt(me.levelNext - me.xp)} XP to level {me.level + 1}</p></div></li>
      <li><Icon name="flame" size={24} className="text-orange" /><div><p className="font-semibold">{me.streak.current === 1 ? "1 day" : `${me.streak.current} days`}</p><p className="text-sm text-mute">Learning streak</p></div></li>
      <li><Icon name="chest" size={24} className="text-yellow" /><div><p className="font-semibold tabular-nums">{chests}/{data.missions.length}</p><p className="text-sm text-mute">Chests opened</p></div></li>
      <li><Icon name="trophy" size={24} className="text-cyan" /><div><p className="font-semibold">{board?.me ? `Place ${board.me.position} this week` : "No place yet"}</p><Link to="/leaderboard" className="text-sm text-blue-ink underline-offset-3 hover:underline">See the leaderboard</Link></div></li>
    </ul>
  );
}
