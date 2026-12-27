import { useEffect, useRef, useState } from "react";
import { api, learnerId } from "./api.js";
import { usePath } from "./router.jsx";
import { ErrorState, Skeleton, toast } from "./academy/kit.jsx";
import TopBar from "./components/TopBar.jsx";
import Hero from "./components/Hero.jsx";
import RouteMap from "./components/RouteMap.jsx";
import LessonList from "./components/LessonList.jsx";
import Stage from "./components/Stage.jsx";
import Pace from "./components/Pace.jsx";
import Tips from "./components/Tips.jsx";
import Tutorial from "./components/Tutorial.jsx";
import Challenges from "./components/Challenges.jsx";
import ChallengePage from "./components/ChallengePage.jsx";

export default function LegacyApp() {
  const id = useRef(learnerId()).current;
  const path = usePath();
  const [roadmap, setRoadmap] = useState(null);
  const [me, setMe] = useState(null);
  const [stats, setStats] = useState(null);
  const [error, setError] = useState("");

  const load = () => {
    setError("");
    Promise.all([api.roadmap(), api.learner(id), api.stats()])
      .then(([r, l, s]) => { setRoadmap(r); setMe(l); setStats(s); })
      .catch((e) => setError(e.message));
  };
  useEffect(load, [id]);

  // Jump to #anchors on the home page after arriving from another page.
  useEffect(() => {
    if (roadmap && path === "/roadmap" && location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
  }, [roadmap, path]);

  // Update the screen at once, then save; roll back if the server refuses.
  async function save(optimistic, request) {
    const before = me;
    setMe(optimistic);
    try {
      setMe(await request());
    } catch (e) {
      setMe(before);
      toast(`Not saved: ${e.message}`, "red");
    }
  }

  const toggle = (key, done) => {
    save({ ...me, done: { ...me.done, [key]: done || undefined } }, () => api.setDone(id, key, done))
      .then(() => key.endsWith("-L") && api.stats().then(setStats).catch(() => {}));
  };
  const setTrack = (track) => save({ ...me, track }, () => api.settings(id, { track }));
  const setHours = (hoursPerWeek) => save({ ...me, hoursPerWeek }, () => api.settings(id, { hoursPerWeek }));
  const setNickname = async (nickname) => {
    try { setMe(await api.settings(id, { nickname })); return true; }
    catch (e) { toast(`Not saved: ${e.message}`, "red"); return false; }
  };
  const reset = () => save({ ...me, done: {} }, () => api.reset(id).then((l) => { toast("Roadmap progress cleared"); return l; }));

  if (error) return <ErrorState error={error} onRetry={load} />;
  if (!roadmap || !me) return <Skeleton>Loading your roadmap…</Skeleton>;

  const done = me.done || {};

  if (path.startsWith("/learn")) {
    return <div className="legacy">
      <Tutorial roadmap={roadmap} done={done} path={path} onToggle={toggle} stats={stats} />
    </div>;
  }

  if (path === "/challenges") {
    return <div className="legacy"><Challenges id={id} me={me} roadmap={roadmap} onNickname={setNickname} /></div>;
  }
  if (path.startsWith("/challenges/")) {
    const cid = decodeURIComponent(path.split("/")[2] || "");
    return <div className="legacy"><ChallengePage cid={cid} id={id} me={me} roadmap={roadmap} onSolved={setMe} /></div>;
  }

  const isCore = (s) => s.core.includes(me.track);
  const first = `/learn/${roadmap.stages[0].id}/0`;
  return (
    <div className="legacy">
      <TopBar active="roadmap" />

      <Hero roadmap={roadmap} me={me} isCore={isCore} stats={stats} onTrack={setTrack} onHours={setHours} start={first} />
      <nav className="jump" aria-label="On this page">
        <a href="#route">Route</a><a href="#lessons">Lessons</a><a href={`#${roadmap.stages[0].id}`}>Stages</a>
        <a href="#pace">Your pace</a><a href="#tips">How to study</a>
      </nav>
      <RouteMap stages={roadmap.stages} done={done} isCore={isCore} hpw={me.hoursPerWeek} />
      <LessonList stages={roadmap.stages} done={done} stats={stats} />
      <div>
        {roadmap.stages.map((s) => (
          <Stage key={s.id} stage={s} done={done} core={isCore(s)} onToggle={toggle} />
        ))}
      </div>
      <Pace roadmap={roadmap} me={me} isCore={isCore} />
      <Tips onReset={reset} />

      <footer className="band"><div className="wrap">
        <span>Time estimates are rough and vary with your background.</span>
        <a href="#top">Back to top</a>
      </div></footer>
    </div>
  );
}
