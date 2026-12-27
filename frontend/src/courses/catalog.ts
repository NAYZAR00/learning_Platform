import { stageStates } from "../academy/stages.jsx";
import type { Me, PyCourse, Stage, Unit, UnitCourse } from "../station/types";

// Every course on the site in one list: the Python course, the six worlds of
// the learning path, and the AI roadmap. Progress is worked out from what the
// server already keeps for each of them, so nothing is stored twice.

export type Level = "Beginner" | "Intermediate" | "Advanced";
export type Status = "new" | "started" | "done";
export interface CourseItem {
  id: string; title: string; text: string; topic: Topic; level: string; levels: Level[]; words: string[];
  lessons: number; hours: number; has: ("quizzes" | "challenges" | "projects" | "certificate")[];
  done: number; total: number; status: Status; locked: boolean; needs: string[];
  to: string; go: string; // the course's own page, and where its button leads
  art: { world?: string; mission?: string; icon: string };
}

export const TOPICS = { python: "Python", math: "Mathematics", data: "Data Science", ai: "AI and Machine Learning" } as const;
export type Topic = keyof typeof TOPICS;
export const LEVELS: Level[] = ["Beginner", "Intermediate", "Advanced"];

export interface PyFull extends PyCourse { course: PyCourse["course"] & { title: string; tagline: string } }
export interface Roadmap { stages: { id: string; name: string; why: string; hours: number; topics: { title: string }[] }[] }

const TOPIC_OF: Record<string, Topic> = { foundations: "python", advanced: "python", math: "math", data: "data", ml: "ai", ai: "ai" };
const MINUTES = { lesson: 5, challenge: 10, checkpoint: 5 };
const state = (done: number, total: number): Status => (total > 0 && done >= total ? "done" : done > 0 ? "started" : "new");

export function catalog(course: UnitCourse, me: Me, py: PyFull, roadmap: Roadmap, ticks: Record<string, unknown>): CourseItem[] {
  const units = new Map(course.units.map((u) => [u.id, u])), names = new Map(course.stages.map((s) => [s.id, s.title]));
  const states = stageStates(course, me) as Record<string, { done: number; total: number; state: string }>;
  const open = new Set(me.open), finished = new Set(me.completed);

  const world = (s: Stage & { topics?: { title: string }[] }): CourseItem => {
    const steps = s.units.flatMap((u) => (units.get(u) as Unit).lessons), st = states[s.id];
    const next = steps.find((l) => l.id === me.current) || steps.find((l) => open.has(l.id) && !finished.has(l.id));
    const to = `/path#${s.id}`;
    return {
      id: s.id, title: s.title, text: s.text, topic: TOPIC_OF[s.id] || "python", level: s.level, levels: [s.level as Level], words: (s.topics || []).map((t) => t.title),
      lessons: steps.length, hours: steps.reduce((n, l) => n + MINUTES[l.kind], 0) / 60, has: ["quizzes", "challenges", "projects"],
      done: st.done, total: st.total, status: state(st.done, st.total), locked: st.state === "locked", needs: s.requires.map((r) => names.get(r) || r),
      to, go: next ? `/lesson/${next.id}` : to, art: { world: s.id, icon: s.icon },
    };
  };

  const mods = py.course.modules, all = mods.flatMap((m) => m.lessons), passed = all.filter((l) => py.lessons[l.id]?.quizPassed).length;
  const doneMods = mods.filter((m) => py.modules[m.id]?.completed).length, next = all.find((l) => py.lessons[l.id]?.unlocked && !py.lessons[l.id].quizPassed);
  const python: CourseItem = {
    id: "python", title: py.course.title, text: py.course.tagline, topic: "python", level: "Beginner to advanced", levels: LEVELS, words: mods.flatMap((m) => [m.title, ...m.topics]),
    lessons: all.length, hours: all.reduce((n, l) => n + l.minutes, 0) / 60, has: ["quizzes", "challenges", "projects", "certificate"],
    done: passed, total: all.length, status: doneMods === mods.length ? "done" : passed ? "started" : "new", locked: false, needs: [],
    to: "/course", go: next ? `/course/lesson/${next.id}` : "/course", art: { mission: "oop", icon: "book" },
  };

  const pages = roadmap.stages.flatMap((s) => s.topics.map((t, i) => ({ key: `${s.id}-${i}`, to: `/learn/${s.id}/${i}`, title: t.title })));
  const read = pages.filter((p) => ticks[p.key]).length;
  const ai: CourseItem = {
    id: "roadmap", title: "AI roadmap", text: "Tutorial pages on the whole of AI, with a plan for the job you want.", topic: "ai", level: "Beginner to advanced", levels: LEVELS, words: [...roadmap.stages.map((s) => s.name), ...pages.map((p) => p.title)],
    lessons: pages.length, hours: roadmap.stages.reduce((n, s) => n + s.hours, 0), has: ["quizzes"],
    done: read, total: pages.length, status: state(read, pages.length), locked: false, needs: [],
    to: "/roadmap", go: pages.find((p) => !ticks[p.key])?.to || "/roadmap", art: { mission: "ai", icon: "compass" },
  };
  return [python, ...course.stages.filter((s) => s.units.length > 0).map(world), ai];
}
