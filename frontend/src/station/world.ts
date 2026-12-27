import { stageStates } from "../academy/stages.jsx";
import type { Me, UnitCourse } from "./types";

// The layout of the Learning World. Places are in units of the 3D scene, from
// its middle; the page turns them into percentages for the links on top.

export type State = "done" | "here" | "open" | "locked";
export interface Spot { id: string; title: string; text: string; icon: string; state: State; done: number; total: number; what: "steps" | "projects"; units: number; needs: string[]; to: string; x: number; y: number; size: number }
export interface Way { from: Spot; to: Spot; state: State; bend: number }

type Layout = { width: number; height: number; at: Record<string, [number, number, number]> };
export const WIDE: Layout = { width: 16.6, height: 9.1, at: {
  foundations: [-6.3, -1.55, 1.12], advanced: [-5.5, 1.95, 0.86], math: [-2.3, 1.45, 1], data: [-1.8, -1.8, 1], ml: [1.55, 0.5, 1.08], ai: [5, 1.95, 1.1], projects: [5.7, -1.8, 1.12],
} };
export const TALL: Layout = { width: 6.4, height: 24.6, at: {
  foundations: [-1.25, 10.4, 1.05], advanced: [1.45, 7.6, 0.85], math: [-1.35, 4.7, 0.98], data: [1.35, 1.5, 0.98], ml: [-1.25, -1.9, 1.02], ai: [1.25, -5.3, 1.04], projects: [-1.05, -8.8, 1.08],
} };
const WAYS: [string, string, number][] = [["foundations", "advanced", 0.12], ["foundations", "math", -0.14], ["foundations", "data", 0.12], ["math", "ml", -0.12], ["data", "ml", 0.14], ["ml", "ai", -0.12], ["ai", "projects", -0.2]];

export interface ProjectList { projects: { id: string; title: string; status: string; difficulty: string; xp: number; hours?: number; text: string; area?: string; needs?: string[] }[] }

export function world(course: UnitCourse, me: Me, projects: ProjectList | null, layout: Layout) {
  const states = stageStates(course, me) as Record<string, { done: number; total: number; state: string; here: boolean }>;
  const names = Object.fromEntries(course.stages.map((s) => [s.id, s.title]));
  const spots = course.stages.filter((s) => layout.at[s.id]).map((s): Spot => {
    const [x, y, size] = layout.at[s.id], st = states[s.id];
    const base = { id: s.id, title: s.title, text: s.text, icon: s.icon, units: s.units.length, needs: s.requires.map((r) => names[r]), x, y, size };
    if (s.id === "projects") { // no lock: there is one to build after each stage
      const list = projects?.projects || [], built = list.filter((p) => p.status === "solved").length;
      return { ...base, state: list.length > 0 && built === list.length ? "done" : "open", done: built, total: list.length, what: "projects", to: "/projects" };
    }
    return { ...base, state: st.state === "done" ? "done" : st.here ? "here" : st.state === "open" ? "open" : "locked", done: st.done, total: st.total, what: "steps", to: `/path#${s.id}` };
  });
  const by = Object.fromEntries(spots.map((s) => [s.id, s]));
  const ways = WAYS.filter(([a, b]) => by[a] && by[b]).map(([a, b, bend]): Way => ({ from: by[a], to: by[b], bend, state: by[a].state === "done" ? "done" : by[b].state !== "locked" && by[a].state !== "locked" && b !== "projects" ? "open" : "locked" }));
  return { spots, ways };
}
