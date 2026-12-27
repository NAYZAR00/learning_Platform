import * as THREE from "three";
import { Builder, seeded, type V3 } from "./build";

// What stands on each island. The landmark says what the stage is about:
// code blocks, gears, solids, bar charts, a decision tree, a neural network
// and a launch pad.

const T = Math.PI * 2;

const LAND: Record<string, (b: Builder) => void> = {
  foundations(b) {
    b.ground(1.25, 1.35, 3, "#3E9E86", "#5B4E8C", "#2B2657");
    b.box([0.62, 0.34, 0.5], "#7C6BE8", [-0.28, 0.17, 0.02]).box([0.5, 0.3, 0.44], "#4D8DFF", [-0.22, 0.49, 0.02]).box([0.34, 0.26, 0.34], "#42D99A", [-0.26, 0.77, 0.02]);
    for (const [y, z, w] of [[0.24, 0.275, 0.34], [0.13, 0.275, 0.22], [0.53, 0.245, 0.26], [0.79, 0.195, 0.16]]) b.light(new THREE.BoxGeometry(w, 0.035, 0.02), "#D8FBFF", { at: [-0.28, y, z] });
    // a screen with a prompt
    b.box([0.56, 0.42, 0.06], "#1B2347", [0.5, 0.36, 0.05], [0, -0.35, 0]).box([0.06, 0.2, 0.06], "#58659A", [0.5, 0.08, 0.05]);
    b.light(new THREE.BoxGeometry(0.46, 0.32, 0.02), "#1F6FB8", { at: [0.488, 0.36, 0.083], turn: [0, -0.35, 0] });
    b.light(new THREE.BoxGeometry(0.2, 0.03, 0.02), "#8EF3FF", { at: [0.42, 0.42, 0.08], turn: [0, -0.35, 0] }).light(new THREE.BoxGeometry(0.28, 0.03, 0.02), "#8EF3FF", { at: [0.455, 0.34, 0.093], turn: [0, -0.35, 0] });
    b.tree([-0.85, 0, 0.3], 1.05).tree([0.05, 0, -0.75], 1.3, "#37A880").tree([0.92, 0, 0.42], 0.8).tree([-0.72, 0, -0.45], 1.15, "#37A880").tree([0.25, 0, 0.78], 0.6);
  },
  advanced(b) {
    b.ground(0.95, 1.1, 8, "#4A6FB5", "#4C4A86", "#26244E");
    b.tube(0.24, 0.8, "#6E8BD6", [-0.15, 0.4, -0.05], 8, 0.18).cone(0.3, 0.3, "#9065FF", [-0.15, 0.95, -0.05], 8);
    for (const y of [0.3, 0.55]) b.light(new THREE.BoxGeometry(0.09, 0.12, 0.02), "#FFD98A", { at: [-0.15, y, 0.18] });
    const gear = (x: number, y: number, z: number, r: number, c: string) => {
      b.add(new THREE.CylinderGeometry(r, r, 0.1, 16), c, { at: [x, y, z], turn: [Math.PI / 2, 0, 0] });
      for (let i = 0; i < 8; i++) b.box([0.08, 0.1, 0.1], c, [x + Math.cos((i / 8) * T) * r * 1.1, y + Math.sin((i / 8) * T) * r * 1.1, z], [0, 0, (i / 8) * T]);
      b.light(new THREE.CylinderGeometry(r * 0.35, r * 0.35, 0.12, 12), "#39D9FF", { at: [x, y, z], turn: [Math.PI / 2, 0, 0] });
    };
    gear(0.4, 0.36, 0.1, 0.25, "#C1CCF2"); gear(0.1, 0.17, 0.42, 0.14, "#8FA1DC");
    b.tree([-0.62, 0, 0.25], 0.9, "#4AA3A8").tree([0.5, 0, -0.45], 1, "#4AA3A8");
  },
  math(b) {
    b.ground(1.12, 1.25, 12, "#8E7BE8", "#5A4797", "#2C2360");
    b.cone(0.42, 0.62, "#F0E8FF", [-0.32, 0.31, -0.1], 4).box([0.17, 0.9, 0.17], "#CDBBFF", [0.42, 0.45, -0.25]).cone(0.12, 0.16, "#FFD98A", [0.42, 0.98, -0.25], 4);
    b.ball(0.2, "#FF9AC4", [0.42, 0.2, 0.36]);
    b.light(new THREE.TorusGeometry(0.27, 0.035, 8, 32), "#C6A6FF", { at: [-0.32, 0.95, -0.1], turn: [1.15, 0.3, 0] }).ball(0.07, "#FFFFFF", [-0.32, 0.95, -0.1], true);
    b.box([0.24, 0.24, 0.24], "#5FB7FF", [-0.05, 0.12, 0.55], [0, 0.5, 0]).box([0.16, 0.16, 0.16], "#42D99A", [-0.72, 0.08, 0.35], [0, 0.2, 0]);
    b.crystal([0.8, 0.14, 0.05], 0.8, "#C6A6FF", 0.2).crystal([-0.82, 0.12, -0.2], 0.7, "#C6A6FF", -0.2);
  },
  data(b) {
    b.ground(1.12, 1.25, 21, "#2F93B8", "#3D4F92", "#1E2857");
    [0.32, 0.56, 0.44, 0.82, 1.08].forEach((h, i) => {
      const x = -0.6 + i * 0.27;
      b.box([0.19, h, 0.19], ["#4D8DFF", "#4AA6FF", "#45BCFF", "#3FCBFF", "#39D9FF"][i], [x, h / 2, -0.22]).light(new THREE.BoxGeometry(0.2, 0.035, 0.2), "#C9F7FF", { at: [x, h + 0.02, -0.22] });
    });
    for (const [x, z, n] of [[0.52, 0.38, 3], [-0.1, 0.5, 2]]) for (let k = 0; k < n; k++) {
      b.tube(0.2, 0.13, k % 2 ? "#8FB4FF" : "#6C95F0", [x, 0.07 + k * 0.16, z], 16);
      b.light(new THREE.CylinderGeometry(0.205, 0.205, 0.02, 16), "#39D9FF", { at: [x, 0.145 + k * 0.16, z] });
    }
    b.crystal([-0.78, 0.18, 0.3], 1.1, "#7DEBFF", 0.15).crystal([-0.62, 0.12, 0.46], 0.7, "#7DEBFF", -0.2).crystal([0.86, 0.13, -0.15], 0.8, "#7DEBFF", 0.2);
  },
  ml(b) {
    b.ground(1.2, 1.35, 33, "#C2659E", "#5E3F88", "#2F1F56");
    // a decision tree, literally
    b.rod([0, 0, 0], [0, 0.55, 0], 0.07, "#8A5A6E");
    const kids: [V3, V3][] = [[[0, 0.55, 0], [-0.42, 0.88, 0.05]], [[0, 0.55, 0], [0.42, 0.88, 0.05]], [[-0.42, 0.88, 0.05], [-0.68, 1.22, 0]], [[-0.42, 0.88, 0.05], [-0.2, 1.24, 0.1]], [[0.42, 0.88, 0.05], [0.2, 1.24, -0.05]], [[0.42, 0.88, 0.05], [0.7, 1.2, 0.05]]];
    kids.forEach(([p, q], i) => { b.rod(p, q, 0.035, "#B98AA0"); b.ball(i < 2 ? 0.12 : 0.15, ["#FFB36B", "#FFB36B", "#FF7DB8", "#C6A6FF", "#FF7DB8", "#7DEBFF"][i], q, true); });
    b.ball(0.13, "#FFD98A", [0, 0.55, 0], true);
    b.box([0.26, 0.26, 0.26], "#7C6BE8", [0.62, 0.13, 0.5], [0, 0.4, 0]).box([0.2, 0.2, 0.2], "#FF9AC4", [-0.62, 0.1, 0.52], [0, 0.2, 0]);
    b.crystal([0.85, 0.15, -0.2], 0.9, "#FFA6D2", 0.2).crystal([-0.88, 0.15, -0.1], 0.9, "#FFA6D2", -0.2).tree([0.1, 0, 0.75], 0.6, "#D98BC0");
  },
  ai(b) {
    b.ground(1.25, 1.45, 41, "#6A55DC", "#45338F", "#221A57");
    // layers of a neural network
    const layers = [[-0.62, 3], [-0.2, 4], [0.22, 4], [0.64, 2]].map(([x, n]) => Array.from({ length: n }, (_, i): V3 => [x, 0.72 + (i - (n - 1) / 2) * 0.31, 0]));
    layers.slice(1).forEach((l, k) => l.forEach((q) => layers[k].forEach((p) => b.rod(p, q, 0.008, "#8F7BFF", true))));
    layers.forEach((l, k) => l.forEach((p) => b.ball(0.085, ["#39D9FF", "#B79CFF", "#B79CFF", "#FF9AE0"][k], p, true)));
    for (const x of [-0.62, 0.64]) b.tube(0.05, 0.22, "#8E7BE8", [x, 0.1, 0], 6);
    b.tube(0.95, 0.06, "#8170EA", [0, 0.03, 0], 24, 0.9);
    for (const [x, z, s] of [[-0.95, 0.35, 1.3], [-0.8, 0.52, 0.8], [0.95, 0.3, 1.2], [0.8, 0.55, 0.7], [0.2, 0.92, 0.7]]) b.crystal([x, 0.16 * s, z], s, "#A98BFF", 0.12);
  },
  projects(b) {
    b.ground(1.3, 1.4, 55, "#C78A4B", "#6A4A6E", "#33244B");
    const rnd = seeded(5);
    for (const [x, z, h, w, c] of [[-0.75, -0.25, 0.75, 0.28, "#6E7BE0"], [-0.42, -0.5, 1.05, 0.3, "#8C6BF0"], [-0.05, -0.55, 0.7, 0.26, "#4D8DFF"], [-0.55, 0.2, 0.42, 0.3, "#9FA9EC"], [-0.15, 0.05, 0.3, 0.26, "#6E7BE0"]] as [number, number, number, number, string][]) {
      b.box([w, h, w], c, [x, h / 2, z]);
      for (let y = 0.14; y < h - 0.06; y += 0.15) for (const dx of [-0.07, 0.07]) if (rnd() > 0.25) b.light(new THREE.BoxGeometry(0.06, 0.06, 0.02), "#FFE2A0", { at: [x + dx, y, z + w / 2] });
    }
    // the rocket, ready to go
    b.tube(0.34, 0.08, "#535C8E", [0.6, 0.04, 0.15], 16);
    b.tube(0.13, 0.62, "#F3F5FF", [0.6, 0.5, 0.15], 12, 0.11).cone(0.13, 0.28, "#FF7D92", [0.6, 0.94, 0.15], 12);
    for (let i = 0; i < 3; i++) b.box([0.16, 0.2, 0.03], "#FF7D92", [0.6 + Math.cos((i / 3) * T + 0.5) * 0.16, 0.28, 0.15 + Math.sin((i / 3) * T + 0.5) * 0.16], [0, -(i / 3) * T - 0.5, 0]);
    b.ball(0.055, "#39D9FF", [0.6, 0.62, 0.265], true).light(new THREE.ConeGeometry(0.09, 0.16, 8), "#FFC857", { at: [0.6, 0.13, 0.15], turn: [Math.PI, 0, 0] });
    b.tree([0.1, 0, 0.72], 0.8).tree([-0.85, 0, 0.5], 0.7).tree([1, 0, -0.3], 0.9);
  },
};

export const hasLand = (id: string) => !!LAND[id];

export function island(id: string, locked: boolean) {
  const b = new Builder(locked);
  LAND[id](b);
  return b.done();
}

// The academy itself: a domed hall between towers, on the largest island.
export function academyIsland() {
  const b = new Builder();
  b.ground(2.1, 2.5, 77, "#4A8F9E", "#574A96", "#231D55", 18);
  const wall = "#CFC8F5", roof = "#5B6BF0", win = "#FFE2A0";
  b.tube(1.05, 0.16, "#8F88C9", [0, 0.08, 0], 20).tube(0.72, 0.95, wall, [0, 0.6, 0], 12).tube(0.8, 0.09, "#A79EE6", [0, 1.1, 0], 12);
  b.add(new THREE.SphereGeometry(0.68, 14, 7, 0, T, 0, Math.PI / 2), roof, { at: [0, 1.13, 0] });
  b.tube(0.1, 0.3, wall, [0, 1.9, 0], 8).cone(0.13, 0.34, "#9065FF", [0, 2.2, 0], 8).ball(0.075, "#39D9FF", [0, 2.45, 0], true);
  for (let i = 0; i < 12; i++) { const a = ((i + 0.5) / 12) * T; b.light(new THREE.BoxGeometry(0.13, 0.34, 0.03), win, { at: [Math.sin(a) * 0.7, 0.66, Math.cos(a) * 0.7], turn: [0, a, 0] }); }
  for (const [x, z, h] of [[-1.05, 0.25, 1.35], [1.05, 0.25, 1.35], [-0.72, -0.9, 1.8], [0.72, -0.9, 1.8]]) {
    b.tube(0.23, h, wall, [x, h / 2, z], 9, 0.2).tube(0.27, 0.08, "#A79EE6", [x, h, z], 9).cone(0.3, 0.55, roof, [x, h + 0.31, z], 9);
    for (const y of [h * 0.35, h * 0.65]) b.light(new THREE.BoxGeometry(0.08, 0.17, 0.03), win, { at: [x, y, z + 0.215] });
    b.rod([x, h + 0.55, z], [x, h + 0.82, z], 0.012, "#CFC8F5").box([0.2, 0.1, 0.01], "#39D9FF", [x + 0.1, h + 0.76, z]);
  }
  // gate, path and the braces of the academy's mark
  b.box([0.42, 0.56, 0.2], "#A79EE6", [0, 0.4, 0.72]).light(new THREE.BoxGeometry(0.22, 0.38, 0.03), "#8EF3FF", { at: [0, 0.33, 0.83] });
  b.box([0.3, 0.02, 0.95], "#B9B2E6", [0, 0.0, 1.35]);
  const brace = (s: number) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0.1, 0.24], [0.02, 0.2], [0.02, 0.07], [-0.07, 0], [0.02, -0.07], [0.02, -0.2], [0.1, -0.24]].map(([x, y]) => new THREE.Vector3(x * s, y, 0))), 24, 0.028, 6);
  b.light(brace(1), "#39D9FF", { at: [-0.15, 1.42, 0.72] }).light(brace(-1), "#39D9FF", { at: [0.15, 1.42, 0.72] });
  for (const [x, z, s] of [[-1.5, 0.7, 1.5], [1.55, 0.75, 1.4], [-0.75, 1.35, 1.1], [0.8, 1.4, 1.2], [-1.65, -0.3, 1.7], [1.7, -0.35, 1.6], [-1.15, 1.05, 0.9], [1.2, 1.1, 0.9]]) b.tree([x, 0, z], s, s > 1.3 ? "#37A880" : "#4CC79A");
  for (const [x, z] of [[-1.85, 0.25], [1.9, 0.2], [0.35, 1.75], [-0.35, 1.75]]) b.crystal([x, 0.2, z], 1, "#A98BFF", 0.1);
  return b.done();
}
