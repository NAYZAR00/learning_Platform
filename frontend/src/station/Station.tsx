import { Suspense, lazy, useEffect, useState, type FormEvent } from "react";
import { AnimatePresence, MotionConfig, motion } from "framer-motion";
import Boundary from "../Boundary.jsx";
import { api } from "../api.js";
import { Link, navigate } from "../router.jsx";
import { Mascot } from "../academy/brand.jsx";
import { useLoad } from "../academy/kit.jsx";
import MissionsCard from "../academy/Missions.jsx";
import Welcome from "../academy/Welcome.jsx";
import Celebration from "./Celebration";
import { Badges, ContinueCard, ProgressPanel, Recommended, Stats, nextUp } from "./Dashboard";
import LearningWorld from "./LearningWorld";
import type { Me, Practice, PyCourse, UnitCourse } from "./types";
import { hasWebGL, useQuality } from "./useQuality";
import { useWins } from "./useWins";
import { WIDE, world, type ProjectList } from "./world";
import "./station.css";

const Hero = lazy(() => import("./scene/Hero"));

// The home page: where to go on, today's missions, the numbers, the Learning
// World, and then everything that helps to decide what to do next.
export default function Station({ id, course, me, refresh }: { id: string; course: UnitCourse; me: Me; refresh: () => Promise<void> }) {
  const [py] = useLoad(() => api.pyCourse(id), [id, me.xp]) as [PyCourse | null, unknown, unknown];
  const [practice] = useLoad(() => api.practice(id), [id, me.xp]) as [Practice | null, unknown, unknown];
  const [projects] = useLoad(() => api.projects(id), [id, me.xp]) as [ProjectList | null, unknown, unknown];
  const { win, clear } = useWins(id, me);
  const { now, other } = nextUp(course, me, py);
  const { spots } = world(course, me, projects, WIDE);
  return (
    <MotionConfig reducedMotion="user">
      <div className="station home">
        <Greeting me={me} to={now?.to || "/practice"} cheer={!!win} />
        <div className="home-day"><MissionsCard me={me} /><ContinueCard now={now} /></div>
        <Stats me={me} py={py} />
        <LearningWorld course={course} me={me} projects={projects} />
        <div className="grid gap-5 lg:grid-cols-[minmax(0,1.55fr)_minmax(0,1fr)]"><ProgressPanel me={me} spots={spots} py={py} /><Badges me={me} /></div>
        <Recommended me={me} course={course} step={other || now} practice={practice} projects={projects} />
        <AskPip />
      </div>
      <Welcome id={id} me={me} refresh={refresh} />
      <AnimatePresence>{win && <Celebration win={win} onClose={clear} />}</AnimatePresence>
    </MotionConfig>
  );
}

function Greeting({ me, to, cheer }: { me: Me; to: string; cheer: boolean }) {
  const { quality, still } = useQuality();
  const [gesture, setGesture] = useState<"wave" | "cheer" | null>("wave");
  const [line, setLine] = useState("");
  useEffect(() => { if (cheer) setGesture("cheer"); }, [cheer]);
  useEffect(() => { if (!gesture) return; const t = setTimeout(() => setGesture(null), 3000); return () => clearTimeout(t); }, [gesture]);
  useEffect(() => { if (!line) return; const t = setTimeout(() => setLine(""), 6000); return () => clearTimeout(t); }, [line]);
  // Touching Pip gets a wave and a tip that fits the learner.
  const touch = () => {
    setGesture("wave");
    const left = me.dailyGoal.target - me.dailyGoal.today;
    const tips = [
      me.streak.activeToday ? "You already practised today. One more round?" : "One short lesson keeps your streak alive.",
      "Stuck on an error? Press Ask Pip and I'll explain it.",
      left <= 0 ? "You reached today's goal. Great work!" : `${left} XP to go for today's goal.`,
    ];
    setLine(tips[(tips.indexOf(line) + 1) % tips.length]);
  };
  const roadmap = () => document.getElementById("world")?.scrollIntoView({ behavior: still ? "auto" : "smooth" });
  return (
    <section className="night hero" aria-labelledby="hello-h">
      <div className="hero-scene">
        {hasWebGL && <Boundary fallback={null}><Suspense fallback={null}><Hero mood={gesture || "idle"} quality={quality} still={still} onRobot={touch} /></Suspense></Boundary>}
      </div>
      <div className="hero-text">
        <h1 id="hello-h">{me.xp === 0 ? "Welcome to Python Academy" : <><span>Welcome back!</span> <span aria-hidden="true">👋</span></>}</h1>
        <p>{me.xp === 0 ? "Your first lesson takes about five minutes." : "Continue your Python journey and complete today's mission!"}</p>
        <div className="mt-6 flex flex-wrap gap-3">
          <Link to={to} className="btn btn-primary min-h-12">{me.xp === 0 ? "Start learning" : "Continue learning"}</Link>
          <button type="button" className="btn hero-ghost min-h-12" onClick={roadmap}>View roadmap</button>
        </div>
      </div>
      <AnimatePresence>{line && <motion.p key={line} role="status" className="st-say" initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }}>{line}</motion.p>}</AnimatePresence>
    </section>
  );
}

// A question for Pip starts here and is sent from Pip's own page.
function AskPip() {
  const [q, setQ] = useState("");
  const go = (e: FormEvent) => {
    e.preventDefault();
    try { if (q.trim()) sessionStorage.setItem("pip-question", q.trim()); } catch { /* it opens empty */ }
    navigate("/pip");
  };
  return (
    <section className="flex flex-col items-center gap-x-6 gap-y-4 rounded-2xl bg-blue-soft p-6 sm:flex-row" aria-labelledby="pip-h">
      <Mascot size={92} />
      <form className="w-full min-w-0 flex-1" onSubmit={go}>
        <h2 id="pip-h" className="text-xl">Stuck on something?</h2>
        <label htmlFor="pip-q" className="mt-0.5 mb-3 block text-mute">Ask Pip, your AI tutor.</label>
        <div className="flex flex-col gap-2 sm:flex-row">
          <input id="pip-q" className="field w-full min-w-0 flex-1" value={q} onChange={(e) => setQ(e.target.value)} maxLength={500} placeholder="How does a for loop work?" autoComplete="off" />
          <button className="btn btn-primary">Ask Pip</button>
        </div>
      </form>
    </section>
  );
}
