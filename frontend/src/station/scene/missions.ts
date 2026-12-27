import * as THREE from "three";
import { Builder, type V3 } from "./build";
import { hasLand, island } from "./islands";

// The places of the practice missions, and their treasure chest. Subjects that
// have an island in the Learning World use that same island here.

const T = Math.PI * 2;
const SAME: Record<string, string> = { fundamentals: "foundations", math: "math", data: "data", ml: "ml", ai: "ai" };

function arch(b: Builder, at: V3, stone: string, light: string, size = 1) {
  const [x, y, z] = at;
  for (const s of [-1, 1]) b.box([0.12 * size, 0.55 * size, 0.14 * size], stone, [x + s * 0.24 * size, y + 0.275 * size, z]);
  b.add(new THREE.TorusGeometry(0.24 * size, 0.065 * size, 6, 14, Math.PI), stone, { at: [x, y + 0.55 * size, z] });
  b.light(new THREE.BoxGeometry(0.36 * size, 0.55 * size, 0.02), light, { at: [x, y + 0.28 * size, z] });
  b.light(new THREE.CircleGeometry(0.18 * size, 16, 0, Math.PI), light, { at: [x, y + 0.555 * size, z + 0.01] });
}

const LAND: Record<string, (b: Builder) => void> = {
  // A museum of values: a whole number, a decimal and a text, each on a stand.
  types(b) {
    b.ground(1.3, 1.35, 14, "#B0608F", "#5E3F88", "#2F1F56");
    b.tube(1, 0.05, "#D59ABF", [0, 0.025, 0.05], 24);
    ([[-0.62, 0.12, 0.34], [0, -0.22, 0.5], [0.62, 0.12, 0.34]] as V3[]).forEach(([x, z, h], i) => {
      b.tube(0.2, h, "#F3E8FF", [x, h / 2 + 0.05, z], 12, 0.17).tube(0.24, 0.05, "#CDBBFF", [x, h + 0.07, z], 12);
      b.light(new THREE.TorusGeometry(0.22, 0.014, 6, 24), ["#39D9FF", "#FFD98A", "#FF9AC4"][i], { at: [x, h + 0.11, z], turn: [Math.PI / 2, 0, 0] });
    });
    b.box([0.23, 0.23, 0.23], "#4D8DFF", [-0.62, 0.6, 0.12], [0.35, 0.6, 0]).ball(0.16, "#FFC857", [0, 0.79, -0.22]);
    b.add(new THREE.CapsuleGeometry(0.09, 0.2, 5, 12), "#FF7DB8", { at: [0.62, 0.61, 0.12], turn: [0, 0, 0.5] });
    b.crystal([-1.02, 0.16, -0.15], 1, "#FFB3DA", 0.15).crystal([1.04, 0.16, -0.12], 1.1, "#FFB3DA", -0.15).tree([-0.42, 0, 0.85], 0.7, "#D98BC0").tree([0.5, 0, 0.82], 0.6, "#D98BC0").tree([0.55, 0, -0.72], 1, "#C06FA8").tree([-0.55, 0, -0.72], 1.1, "#C06FA8");
  },
  // A road that forks: green gate or red gate.
  conditionals(b) {
    b.ground(1.35, 1.35, 27, "#B58A3E", "#6A4A6E", "#33244B");
    for (let i = 0; i < 4; i++) b.box([0.24, 0.03, 0.15], "#F2DFAE", [0, 0.02, 0.98 - i * 0.19]);
    for (const s of [-1, 1]) for (let i = 0; i < 4; i++) b.box([0.22, 0.03, 0.15], "#F2DFAE", [s * (0.14 + i * 0.17), 0.02, 0.22 - i * 0.13], [0, s * -0.75, 0]);
    arch(b, [-0.78, 0, -0.36], "#D9CFFA", "#42D99A", 1.15);
    arch(b, [0.78, 0, -0.36], "#D9CFFA", "#FF7D92", 1.15);
    b.box([0.07, 0.8, 0.07], "#7B5140", [0, 0.4, -0.12]);
    b.box([0.42, 0.13, 0.05], "#42D99A", [-0.18, 0.68, -0.07], [0, 0, 0.08]).box([0.42, 0.13, 0.05], "#FF7D92", [0.18, 0.5, -0.07], [0, 0, -0.08]);
    b.light(new THREE.OctahedronGeometry(0.1), "#FFE2A0", { at: [0, 0.95, -0.12] });
    b.tree([-1.05, 0, 0.35], 0.9, "#8FBF5A").tree([1.05, 0, 0.35], 0.9, "#8FBF5A").tree([0, 0, -0.85], 1.3, "#7DAE4E").tree([-0.5, 0, 0.75], 0.6, "#8FBF5A").tree([0.5, 0, 0.78], 0.55, "#8FBF5A");
  },
  // Rings within rings, and a small train that never stops.
  loops(b) {
    b.ground(1.35, 1.35, 36, "#2E8FA8", "#3D4F92", "#1E2857");
    b.add(new THREE.TorusGeometry(0.98, 0.045, 6, 40), "#C9D6FF", { at: [0, 0.05, 0], turn: [Math.PI / 2, 0, 0] });
    for (let i = 0; i < 18; i++) b.box([0.2, 0.03, 0.05], "#5B6BA8", [Math.cos((i / 18) * T) * 0.98, 0.02, Math.sin((i / 18) * T) * 0.98], [0, -(i / 18) * T, 0]);
    [1.05, 1.32, 1.58].forEach((a, i) => b.box([0.17, 0.17, 0.25], ["#FF9A5C", "#FFC857", "#42D99A"][i], [Math.cos(a) * 0.98, 0.17, Math.sin(a) * 0.98], [0, -a, 0]));
    b.add(new THREE.TorusGeometry(0.6, 0.07, 8, 40), "#7C6BE8", { at: [0, 0.68, -0.1] });
    b.light(new THREE.TorusGeometry(0.44, 0.03, 8, 40), "#39D9FF", { at: [0, 0.68, -0.1], turn: [0, 0.5, 0] }).light(new THREE.TorusGeometry(0.29, 0.024, 8, 32), "#C6A6FF", { at: [0, 0.68, -0.1], turn: [0.5, -0.5, 0] });
    b.ball(0.12, "#FFFFFF", [0, 0.68, -0.1], true).box([0.5, 0.1, 0.3], "#4E5BA6", [0, 0.05, -0.1]);
    b.crystal([-1.1, 0.15, -0.35], 0.9, "#7DEBFF", 0.15).crystal([1.12, 0.15, -0.3], 0.9, "#7DEBFF", -0.15).tree([-0.62, 0, -0.8], 1.1, "#4AB6A8").tree([0.62, 0, -0.82], 1.2, "#4AB6A8");
  },
  // A storehouse: a rack with labelled drawers (a dictionary) and a row of crates (a list).
  collections(b) {
    b.ground(1.35, 1.35, 44, "#3E6FC4", "#454A8C", "#22245A");
    b.box([1.15, 1.05, 0.32], "#6B4A7E", [-0.18, 0.53, -0.42]);
    const c = ["#FF9A5C", "#42D99A", "#39D9FF", "#FFC857", "#FF7DB8", "#9F8CFF"];
    for (let y = 0; y < 3; y++) for (let x = 0; x < 4; x++) {
      const px = -0.6 + x * 0.28, py = 0.22 + y * 0.31;
      b.box([0.23, 0.25, 0.06], c[(x * 2 + y * 3) % 6], [px, py, -0.25]).light(new THREE.BoxGeometry(0.1, 0.035, 0.02), "#FFFFFF", { at: [px, py + 0.05, -0.21] });
    }
    b.box([1.27, 0.08, 0.42], "#8A6A9E", [-0.18, 1.09, -0.42]);
    for (let i = 0; i < 5; i++) b.box([0.22, 0.2 + 0.03 * i, 0.22], c[i], [-0.78 + i * 0.29, 0.1 + 0.015 * i, 0.5]).light(new THREE.BoxGeometry(0.12, 0.03, 0.02), "#E9F4FF", { at: [-0.78 + i * 0.29, 0.12, 0.615] });
    b.box([0.3, 0.3, 0.3], "#B98A5E", [0.82, 0.15, -0.2], [0, 0.3, 0]).box([0.24, 0.24, 0.24], "#D3A673", [0.8, 0.42, -0.2], [0, 0.7, 0]);
    b.tree([1.02, 0, 0.35], 0.9).tree([-1.08, 0, 0.05], 1.05).tree([0.75, 0, -0.72], 1.25, "#37A880").crystal([-1.02, 0.12, 0.45], 0.7, "#8FC2FF", 0.1);
  },
  // A machine: something goes in, something else comes out.
  functions(b) {
    b.ground(1.35, 1.35, 52, "#6A55DC", "#45338F", "#221A57");
    b.box([0.85, 0.62, 0.55], "#8E7BE8", [0, 0.37, -0.12]).box([0.95, 0.08, 0.65], "#B9A9FF", [0, 0.71, -0.12]).box([0.95, 0.1, 0.65], "#5747B8", [0, 0.05, -0.12]);
    b.light(new THREE.BoxGeometry(0.4, 0.24, 0.02), "#1F6FB8", { at: [0, 0.45, 0.165] });
    for (const [x, y, w] of [[-0.06, 0.5, 0.2], [-0.02, 0.44, 0.28], [-0.09, 0.38, 0.14]]) b.light(new THREE.BoxGeometry(w, 0.025, 0.02), "#8EF3FF", { at: [x, y, 0.18] });
    b.add(new THREE.CylinderGeometry(0.26, 0.09, 0.28, 12), "#FFC857", { at: [-0.18, 0.92, -0.12] }).tube(0.08, 0.42, "#5747B8", [0.26, 0.95, -0.2], 8).light(new THREE.CylinderGeometry(0.085, 0.085, 0.05, 8), "#FF9AE0", { at: [0.26, 1.18, -0.2] });
    b.ball(0.09, "#39D9FF", [-0.18, 1.3, -0.12], true).ball(0.06, "#39D9FF", [-0.26, 1.5, -0.12], true);
    for (const s of [-1, 1]) b.box([0.55, 0.08, 0.32], "#454F8C", [s * 0.76, 0.2, -0.08]).box([0.08, 0.18, 0.28], "#353C70", [s * 0.92, 0.09, -0.08]);
    b.box([0.17, 0.17, 0.17], "#9FA9EC", [-0.86, 0.33, -0.08], [0, 0.4, 0]).light(new THREE.OctahedronGeometry(0.12), "#42D99A", { at: [0.72, 0.4, -0.08] }).light(new THREE.OctahedronGeometry(0.09), "#42D99A", { at: [0.95, 0.38, -0.08] });
    b.add(new THREE.CylinderGeometry(0.19, 0.19, 0.08, 14), "#D9E0FF", { at: [0.44, 0.28, 0.24], turn: [Math.PI / 2, 0, 0] });
    for (let i = 0; i < 8; i++) b.box([0.06, 0.08, 0.08], "#D9E0FF", [0.44 + Math.cos((i / 8) * T) * 0.21, 0.28 + Math.sin((i / 8) * T) * 0.21, 0.24], [0, 0, (i / 8) * T]);
    b.crystal([-0.75, 0.16, 0.62], 0.9, "#A98BFF", 0.12).crystal([0.95, 0.15, 0.5], 0.8, "#A98BFF", -0.12).tree([0.6, 0, -0.8], 1, "#5BA8D0").tree([-0.65, 0, -0.78], 1.1, "#5BA8D0").tree([0, 0, 0.85], 0.55, "#5BA8D0");
  },
  // Three houses from one plan.
  oop(b) {
    b.ground(1.35, 1.35, 61, "#C26F45", "#6A4A6E", "#33244B");
    ([[-0.72, 0.15, "#4D8DFF"], [0, -0.25, "#42D99A"], [0.72, 0.15, "#FF7DB8"]] as [number, number, string][]).forEach(([x, z, c]) => {
      b.box([0.42, 0.4, 0.4], "#F6EBDD", [x, 0.2, z]).add(new THREE.ConeGeometry(0.38, 0.32, 4), c, { at: [x, 0.56, z], turn: [0, Math.PI / 4, 0] });
      b.box([0.11, 0.2, 0.02], c, [x - 0.07, 0.1, z + 0.205]).light(new THREE.BoxGeometry(0.1, 0.1, 0.02), "#FFE2A0", { at: [x + 0.1, 0.25, z + 0.205] }).box([0.07, 0.2, 0.07], "#A46A52", [x + 0.13, 0.66, z - 0.06]);
    });
    // the plan
    b.light(new THREE.BoxGeometry(0.74, 0.44, 0.02), "#1F5FB0", { at: [0, 1.12, -0.5] });
    for (const [x, y, w, h] of [[0, 1.27, 0.5, 0.02], [0, 0.99, 0.5, 0.02], [-0.25, 1.13, 0.02, 0.3], [0.25, 1.13, 0.02, 0.3], [0, 1.13, 0.5, 0.015]]) b.light(new THREE.BoxGeometry(w, h, 0.03), "#C9F1FF", { at: [x, y, -0.49] });
    b.box([0.04, 0.95, 0.04], "#7B5140", [-0.3, 0.47, -0.52]).box([0.04, 0.95, 0.04], "#7B5140", [0.3, 0.47, -0.52]);
    b.tree([-1.08, 0, -0.35], 1.15, "#8FBF5A").tree([1.08, 0, -0.35], 1.1, "#8FBF5A").tree([-0.32, 0, 0.75], 0.7, "#8FBF5A").tree([0.38, 0, 0.72], 0.65, "#8FBF5A");
  },
  // A maze with its shortest way lit.
  algorithms(b) {
    b.ground(1.35, 1.35, 71, "#4A6FB5", "#4C4A86", "#26244E");
    const maze = ["#########", "#.......#", "#.###.#.#", "#...#.#.#", "###.#.#.#", "#...#...#", "#########"];
    maze.forEach((row, r) => [...row].forEach((ch, k) => {
      if (ch === "#" && !(r === 6 && k === 1) && !(r === 0 && k === 7)) b.box([0.19, 0.24, 0.19], (r + k) % 2 ? "#A9B8EE" : "#96A7E6", [-0.76 + k * 0.19, 0.12, -0.52 + r * 0.19]);
    }));
    for (const [k, r] of [[1, 6], [1, 5], [2, 5], [3, 5], [3, 4], [3, 3], [2, 3], [1, 3], [1, 2], [1, 1], [2, 1], [3, 1], [4, 1], [5, 1], [6, 1], [7, 1], [7, 0]]) b.light(new THREE.BoxGeometry(0.1, 0.03, 0.1), "#39D9FF", { at: [-0.76 + k * 0.19, 0.03, -0.52 + r * 0.19] });
    b.box([0.035, 0.75, 0.035], "#E9EEFF", [0.57, 0.37, -0.72]).box([0.32, 0.2, 0.02], "#FF7D92", [0.74, 0.65, -0.72]);
    b.crystal([-1.08, 0.18, 0.1], 1.1, "#8FB4FF", 0.12).crystal([1.08, 0.18, 0.15], 1, "#8FB4FF", -0.12).tree([-0.6, 0, -0.86], 1.15, "#4AA3A8").tree([1, 0, -0.4], 0.9, "#4AA3A8").tree([0.4, 0, 0.92], 0.6, "#4AA3A8");
  },
};

export function missionIsland(id: string, locked: boolean) {
  if (SAME[id]) return island(SAME[id], locked);
  if (!LAND[id]) return island(hasLand(id) ? id : "foundations", locked);
  const b = new Builder(locked);
  LAND[id](b);
  return b.done();
}

// Small rocks that drift beside a mission's island.
export function islets(locked: boolean) {
  const b = new Builder(locked);
  b.tree([0, 0, 0], 1.2).tree([0.22, 0, 0.1], 0.8, "#4CC79A").crystal([-0.26, 0.15, 0.1], 0.9, "#A98BFF", 0.1);
  b.ground(0.5, 0.65, 90, "#4A8F9E", "#574A96", "#231D55", 10);
  return b.done();
}

export type ChestState = "locked" | "ready" | "open";
export function chest(state: ChestState) {
  const b = new Builder(state === "locked"), wood = "#7A48C8", dark = "#56309A", gold = "#FFC857", w = 1.2, d = 0.74;
  b.box([w, 0.5, d], wood, [0, 0.27, 0]).box([w + 0.06, 0.09, d + 0.06], gold, [0, 0.05, 0]).box([w + 0.05, 0.07, d + 0.05], gold, [0, 0.52, 0]);
  for (const x of [-0.42, 0.42]) b.box([0.12, 0.5, d + 0.05], gold, [x, 0.27, 0]);
  // the lid, closed or thrown back
  const lid = (g: THREE.BufferGeometry, color: string, x: number) => {
    const open = state === "open" ? -1.75 : 0;
    g.rotateZ(Math.PI / 2);
    g.translate(x, 0, d / 2);
    g.rotateX(open);
    b.add(g, color, { at: [0, 0.56, -d / 2] });
  };
  lid(new THREE.CylinderGeometry(d / 2, d / 2, w, 14, 1, false, 0, Math.PI), wood, 0);
  for (const x of [-0.42, 0.42]) lid(new THREE.CylinderGeometry(d / 2 + 0.03, d / 2 + 0.03, 0.12, 14, 1, false, 0, Math.PI), gold, x);
  if (state === "open") {
    // the inside of the lid
    const panel = new THREE.BoxGeometry(w, 0.05, d);
    panel.translate(0, 0, d / 2).rotateX(-1.75);
    b.add(panel, dark, { at: [0, 0.56, -d / 2] });
    b.light(new THREE.BoxGeometry(w - 0.16, 0.05, d - 0.14), "#FFF0B8", { at: [0, 0.54, 0] });
    for (let i = 0; i < 16; i++) b.light(new THREE.CylinderGeometry(0.085, 0.085, 0.03, 12), i % 3 ? "#FFD25E" : "#FFE9A8", { at: [-0.44 + ((i * 0.37) % 0.9), 0.6 + (i % 4) * 0.045, -0.2 + ((i * 0.23) % 0.42)], turn: [0.5 + i, 0, i * 0.7] });
    b.light(new THREE.OctahedronGeometry(0.13), "#39D9FF", { at: [-0.2, 0.8, 0.02] }).light(new THREE.OctahedronGeometry(0.11), "#FF7DB8", { at: [0.24, 0.77, 0.06] }).light(new THREE.OctahedronGeometry(0.1), "#42D99A", { at: [0.03, 0.9, -0.08] });
  } else {
    b.box([0.24, 0.27, 0.08], gold, [0, 0.52, d / 2 + 0.03]);
    b.light(new THREE.CylinderGeometry(0.05, 0.05, 0.05, 12), state === "ready" ? "#39D9FF" : dark, { at: [0, 0.53, d / 2 + 0.07], turn: [Math.PI / 2, 0, 0] });
    if (state === "ready") b.light(new THREE.BoxGeometry(w - 0.02, 0.025, d + 0.07), "#FFF0B8", { at: [0, 0.565, 0] });
  }
  return b.done();
}
