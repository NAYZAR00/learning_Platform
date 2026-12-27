import { useEffect, useMemo, useState } from "react";
import { api } from "../api.js";
import { Offline, WeeklyMissions } from "../academy/Practice.jsx";
import { Icon } from "../academy/icons.jsx";
import { EmptyState, ErrorState, Skeleton, toast, useLoad } from "../academy/kit.jsx";
import { useAnnounced } from "../academy/seen.js";
import { tr } from "../i18n/index.js";
import { Link } from "../router.jsx";
import type { Earned, Me, Practice, PracticeItem, PracticeMission } from "../station/types";
import "../station/station.css";
import "./missions.css";
import { MissionCard } from "./MissionCard";
import { MissionFilters, NO_FINE, isFine, type Fine, type MissionStatus } from "./MissionFilters";
import { MissionHero } from "./MissionHero";
import { XPNotification, type Reward } from "./XPNotification";

const topicInUrl = () => new URLSearchParams(location.search).get("topic") || "all"; // ?topic=loops

export default function MissionsPage({ id, me, setMe }: { id: string; me: Me; setMe: (me: Me) => void }) {
  const [loaded, error, retry] = useLoad(() => api.practice(id), [id]) as [Practice | null, Error | null, () => void];
  const [data, setData] = useState<Practice | null>(null);
  const [status, setStatus] = useState<MissionStatus>("all");
  const [fine, setFine] = useState<Fine>(() => ({ ...NO_FINE, topic: topicInUrl() }));
  const [busy, setBusy] = useState("");
  const [reward, setReward] = useState<Reward | null>(null);
  useEffect(() => { if (loaded) setData(loaded); }, [loaded]);
  useAnnounced(reward?.earned);
  // Links to a topic also work while this page is open.
  useEffect(() => {
    const read = () => { setFine({ ...NO_FINE, topic: topicInUrl() }); setStatus("all"); };
    addEventListener("popstate", read);
    return () => removeEventListener("popstate", read);
  }, []);

  const shown = useMemo(() => {
    if (!data) return [];
    const needle = fine.q.trim().toLowerCase();
    return data.missions.filter((m) => status === "all" || m.status === status).map((m) => ({
      m, list: data.challenges.filter((c) => c.category === m.id && (fine.topic === "all" || c.category === fine.topic) && (fine.diff === "all" || c.difficulty === fine.diff) && (fine.kind === "all" || c.kind === fine.kind) &&
        (!needle || [c.title, data.kinds[c.kind], m.title].some((s) => s.toLowerCase().includes(needle) || tr(s).toLowerCase().includes(needle)))),
    })).filter((x) => x.list.length > 0);
  }, [data, status, fine]);

  if (error) return <ErrorState title="The missions didn't load" error={error.message} onRetry={retry} />;
  if (!data) return <Skeleton>Loading the missions…</Skeleton>;

  // Next: something tried but not solved, then the rest of a started mission.
  const statuses = data.stats.statuses, state = (c: PracticeItem) => data.missions.find((m) => m.id === c.category);
  const open = data.challenges.filter((c) => !state(c)?.locked && statuses[c.id]?.status !== "solved");
  const next = open.find((c) => statuses[c.id]) || open.find((c) => state(c)?.status === "started") || open[0];
  const clear = () => { setStatus("all"); setFine(NO_FINE); if (location.search) history.replaceState(null, "", "/practice"); };

  async function openChest(m: PracticeMission) {
    if (busy) return;
    setBusy(m.id);
    try {
      const r = await api.openChest(id, m.id) as { mission: PracticeMission; xp: number; earned: Earned; summary: Me };
      setData((d) => d && { ...d, missions: d.missions.map((x) => (x.id === m.id ? r.mission : x)) });
      setMe(r.summary);
      if (r.xp) setReward({ title: "Treasure chest opened", xp: r.xp, chest: true, earned: r.earned, me: r.summary, mission: r.mission });
      else toast("You already opened this chest");
    } catch (e) {
      toast((e as Error).message, "red");
    } finally {
      setBusy("");
    }
  }

  return (
    <>
      <MissionHero id={id} me={me} data={data} next={next} />
      {!data.runner && <div className="mt-6 -mb-6"><Offline /></div>}
      <h2 className="sr-only">Missions</h2>
      <MissionFilters data={data} status={status} onStatus={setStatus} fine={fine} onFine={setFine} />
      <p className={isFine(fine) ? "mb-4 flex items-center gap-3 text-mute" : "sr-only"} role="status">
        <span>{shown.length === 1 ? "1 mission" : `${shown.length} missions`}</span>
        {isFine(fine) && <button type="button" className="link" onClick={clear}>Clear the filters</button>}
      </p>
      {shown.length > 0 ? (
        <ul className="quest-grid">{shown.map(({ m, list }) => <MissionCard key={m.id} m={m} list={list} data={data} busy={busy === m.id} onOpen={() => openChest(m)} />)}</ul>
      ) : (
        <div className="card">
          {status === "done" && !isFine(fine)
            ? <EmptyState mood="happy" title="No completed missions yet" action={<button type="button" className="btn btn-primary" onClick={clear}>See all missions</button>}>Solve the three challenges of a mission to complete it and unlock its chest.</EmptyState>
            : status === "started" && !isFine(fine)
              ? <EmptyState mood="happy" title="No missions in progress" action={<button type="button" className="btn btn-primary" onClick={clear}>See all missions</button>}>Open any challenge and run your code to start its mission.</EmptyState>
              : <EmptyState mood="wow" title="No missions match" action={<button type="button" className="btn btn-white" onClick={clear}>Clear the filters</button>}>Try fewer filters or another word.</EmptyState>}
        </div>
      )}

      <div className="mt-10 grid items-start gap-5 lg:grid-cols-2">
        <WeeklyMissions missions={data.stats.missions} />
        <section className="card" aria-labelledby="more-h">
          <h2 id="more-h" className="card-title">More ways to practise</h2>
          <ul className="mt-2 divide-y divide-line">
            {MORE.map((m) => (
              <li key={m.to}>
                <Link to={m.to} className="group flex items-center gap-4 py-3.5">
                  <Icon name={m.icon} size={24} className="shrink-0 text-primary" />
                  <span className="min-w-0 flex-1"><span className="block font-semibold group-hover:text-blue-ink">{m.title}</span><span className="block text-[15px] text-mute">{m.text}</span></span>
                  <Icon name="chevron" size={18} className="shrink-0 text-mute" />
                </Link>
              </li>
            ))}
          </ul>
        </section>
      </div>
      {reward && <XPNotification key={reward.title} reward={reward} onClose={() => setReward(null)} />}
    </>
  );
}

// The older practice pages.
const MORE = [
  { to: "/challenges", icon: "trophy", title: "Classic challenges", text: "Short AI and data problems with a points table." },
  { to: "/learn/found/0", icon: "book", title: "Tutorial pages", text: "Read a topic, run the examples and take a quick quiz." },
];
