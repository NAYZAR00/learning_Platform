import { useEffect, useState, type ReactNode } from "react";
import { Link } from "../router.jsx";
import { Icon } from "../academy/icons.jsx";
import { Logo, Mascot } from "../academy/brand.jsx";
import { CloseButton, Dialog } from "../academy/kit.jsx";
import { Bar } from "../academy/ui.jsx";
import type { Me } from "../station/types";
import Curriculum, { type Group } from "./Curriculum";
import "./mission.css";

export type Stage = "learn" | "practice" | "quiz";
export interface Hearts { count: number; nextAt: string | null }
export interface Tab { id: Stage; label: string; icon: string; done: boolean; note?: string }

interface Props {
  back: { to: string; label: string }; where: string; title: string;
  progress: { done: number; total: number };
  me: Me; hearts: Hearts; free: boolean; onPip?: () => void;
  curriculum: { title: string; to: string; done: number; total: number; groups: Group[] };
  tabs: Tab[]; stage: Stage; onStage: (s: Stage) => void;
  prev?: { to: string; title: string }; next?: { to: string; title: string; locked: boolean };
  completed: boolean; onComplete: () => void;
  work?: ReactNode; children: ReactNode; bare?: boolean;
}

// The parts of a mission: the course on the left, the lesson in the middle, the
// code on the right, and the way through it at the bottom. Smaller screens put
// the code under the lesson and the course in a drawer.
export default function MissionFrame(p: Props) {
  const [list, setList] = useState(false);
  const wide = useWide();
  const { completed, next } = p;
  return (
    <div className="mission-screen">
      <a href="#mission" className="sr-only z-50 rounded-lg bg-card px-4 py-2 font-medium focus:not-sr-only focus:fixed focus:top-3 focus:left-3">Skip to the mission</a>
      <header className="mission-top">
        <Link to="/" aria-label="Python Academy home" className="hidden lg:block"><Logo compact /></Link>
        <Link to={p.back.to} className="icon-btn" aria-label={p.back.label} title={p.back.label}><Icon name="back" size={22} /></Link>
        {!wide && <button type="button" className="icon-btn" onClick={() => setList(true)} aria-haspopup="dialog" aria-label="Course contents" title="Course contents"><Icon name="list" size={22} /></button>}
        <div className="min-w-0 flex-1">
          <p className="hidden truncate text-sm text-mute sm:block">{p.where}</p>
          <div className="flex items-center gap-3">
            <p className="truncate font-display font-semibold">{p.title}</p>
            <Bar value={p.progress.done} max={p.progress.total} label="Mission progress" className="hidden max-w-[180px] min-w-[70px] md:block" />
          </div>
        </div>
        {p.onPip && <button type="button" onClick={p.onPip} className="chip min-h-11 shrink-0 text-blue-ink hover:bg-blue-soft" aria-haspopup="dialog" aria-label="Ask Pip, the tutor"><Mascot size={26} /><span className="hidden sm:inline">Ask Pip</span></button>}
        <span className={`chip shrink-0 max-sm:px-1 ${p.free ? "text-blue-ink" : "text-red-ink"}`} title={p.free ? "Practice: no hearts lost" : `${p.hearts.count} hearts`}>
          <Icon name="heart" size={22} className={p.free ? "text-blue" : "text-red"} />
          <span className="tabular-nums" aria-hidden="true">{p.free ? "∞" : p.hearts.count}</span>
          <span className="sr-only">{p.free ? "Practice mode: wrong answers cost no hearts" : `${p.hearts.count} hearts`}</span>
        </span>
        <span className="chip hidden shrink-0 sm:inline-flex" title={`${p.me.xp} XP`}><Icon name="bolt" size={20} className="text-yellow" /><span className="tabular-nums">{p.me.xp.toLocaleString()}</span><span className="sr-only">XP</span></span>
      </header>

      <div className={`mission-body ${p.work ? "has-work" : ""}`}>
        {wide && <aside className="mission-list" aria-label="Course contents"><Curriculum {...p.curriculum} /></aside>}
        <main id="mission" className="mission-read" tabIndex={-1}><div className={p.bare ? "" : "mission-column"}>{p.children}</div></main>
        {p.work && <section className="mission-work" aria-label="Python editor">{p.work}</section>}
      </div>

      <nav className="mission-nav" aria-label="Mission">
        <span className="flex justify-start">
          {p.prev && <Link to={p.prev.to} className="btn btn-ghost px-3" aria-label={`Previous mission: ${p.prev.title}`} title={p.prev.title}><Icon name="back" size={18} /><span className="hidden lg:inline">Previous mission</span></Link>}
        </span>
        <div className="mission-tabs" role="group" aria-label="Parts of the mission">
          {p.tabs.map((t) => (
            <button key={t.id} type="button" aria-current={p.stage === t.id ? "step" : undefined} onClick={() => p.onStage(t.id)}>
              <Icon name={t.done ? "check" : t.icon} size={18} strokeWidth={t.done ? 2.8 : 2} className={t.done ? "text-green" : ""} />
              <span>{t.label}</span>{t.note && <small className="hidden sm:inline">{t.note}</small>}
              {t.done && <span className="sr-only">Done</span>}
            </button>
          ))}
        </div>
        <span className="flex justify-end gap-2">
          {!completed && <button type="button" className="btn btn-primary px-3 sm:px-5" onClick={p.onComplete}><Icon name="flag" size={18} /><span className="hidden sm:inline">Complete mission</span><span className="sr-only sm:hidden">Complete mission</span></button>}
          {next && (next.locked
            ? <span className="btn btn-white hidden opacity-60 lg:inline-flex" title="Complete this mission to open the next one"><Icon name="lock" size={18} /> Next mission</span>
            : <Link to={next.to} className={`btn ${completed ? "btn-primary" : "btn-white hidden lg:inline-flex"} px-3 sm:px-5`} title={next.title} aria-label={`Next mission: ${next.title}`}><span className="hidden sm:inline">Next mission</span><Icon name="chevron" size={18} /></Link>)}
        </span>
      </nav>

      {list && !wide && (
        <Dialog side="right" labelledby="contents-h" label={undefined} onClose={() => setList(false)}>
          <div className="flex items-center justify-between px-5 pt-3"><h2 id="contents-h" className="text-xl">Course contents</h2><CloseButton onClick={() => setList(false)} /></div>
          <div className="p-3"><Curriculum {...p.curriculum} /></div>
        </Dialog>
      )}
    </div>
  );
}

function useWide() {
  const q = "(min-width: 1240px)";
  const [wide, setWide] = useState(() => matchMedia(q).matches);
  useEffect(() => { const m = matchMedia(q), on = () => setWide(m.matches); m.addEventListener("change", on); return () => m.removeEventListener("change", on); }, []);
  return wide;
}

// The part of the mission that is open lives in the address (#practice), so
// Back, reload and links from other pages all find it. `rest` is a task's id.
export function useStage(allowed: Stage[]): [Stage, string, (s: Stage, rest?: string) => void] {
  const read = (): [Stage, string] => { const [s, rest = ""] = location.hash.slice(1).split("/"); return allowed.includes(s as Stage) ? [s as Stage, rest] : ["learn", ""]; };
  const [at, setAt] = useState(read);
  useEffect(() => { const on = () => setAt(read()); addEventListener("popstate", on); return () => removeEventListener("popstate", on); }, []);
  const go = (s: Stage, rest = "") => {
    history.pushState(null, "", `${location.pathname}#${s}${rest && `/${rest}`}`);
    setAt([s, rest]);
  };
  useEffect(() => { document.getElementById("mission")?.scrollTo(0, 0); document.querySelector(".mission-body")?.scrollTo(0, 0); }, [at[0], at[1]]);
  return [at[0], at[1], go];
}
