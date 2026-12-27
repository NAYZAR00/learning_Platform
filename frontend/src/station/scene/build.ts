import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";

// Low-poly building blocks for the floating islands. Everything on an island
// is merged into two meshes, one lit and one glowing, so a whole world of them
// costs only a few draw calls.

export type V3 = [number, number, number];
interface Place { at?: V3; turn?: V3; size?: number | V3 }

const NIGHT = new THREE.Color("#2A3458");

// The same "random" numbers every time, so an island never changes its shape.
export function seeded(seed: number) {
  let s = seed * 9301 + 49297;
  return () => { s = (s * 9301 + 49297) % 233280; return s / 233280; };
}

export class Builder {
  private solid: THREE.BufferGeometry[] = [];
  private glow: THREE.BufferGeometry[] = [];
  // locked islands lose their colour and their lights
  constructor(private locked = false) {}

  add(geo: THREE.BufferGeometry, color: string, { at = [0, 0, 0], turn = [0, 0, 0], size = 1 }: Place = {}, lit = false) {
    const g = geo.index ? geo.toNonIndexed() : geo.clone();
    geo.dispose();
    for (const k of Object.keys(g.attributes)) if (k !== "position") g.deleteAttribute(k);
    const s = typeof size === "number" ? new THREE.Vector3(size, size, size) : new THREE.Vector3(...size);
    g.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(...at), new THREE.Quaternion().setFromEuler(new THREE.Euler(...turn)), s));
    g.computeVertexNormals();
    const c = new THREE.Color(color);
    if (this.locked) c.lerp(NIGHT, lit ? 0.8 : 0.72);
    const n = g.attributes.position.count, col = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) c.toArray(col, i * 3);
    g.setAttribute("color", new THREE.BufferAttribute(col, 3));
    (lit && !this.locked ? this.glow : this.solid).push(g);
    return this;
  }
  light(geo: THREE.BufferGeometry, color: string, place?: Place) { return this.add(geo, color, place, true); }

  box(size: V3, color: string, at: V3, turn?: V3) { return this.add(new THREE.BoxGeometry(...size), color, { at, turn }); }
  tube(r: number, h: number, color: string, at: V3, sides = 10, top = r) { return this.add(new THREE.CylinderGeometry(top, r, h, sides), color, { at }); }
  cone(r: number, h: number, color: string, at: V3, sides = 8) { return this.add(new THREE.ConeGeometry(r, h, sides), color, { at }); }
  ball(r: number, color: string, at: V3, lit = false) { return this.add(new THREE.IcosahedronGeometry(r, lit ? 2 : 1), color, { at }, lit); }
  rod(a: V3, b: V3, r: number, color: string, lit = false) {
    const p = new THREE.Vector3(...a), q = new THREE.Vector3(...b), d = q.clone().sub(p);
    const e = new THREE.Euler().setFromQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize()));
    return this.add(new THREE.CylinderGeometry(r, r, d.length(), 5), color, { at: p.add(q).multiplyScalar(0.5).toArray() as V3, turn: [e.x, e.y, e.z] }, lit);
  }
  tree(at: V3, size = 1, color = "#3FB88A") {
    const [x, y, z] = at;
    this.tube(0.035 * size, 0.16 * size, "#6B4A3A", [x, y + 0.08 * size, z], 5);
    this.cone(0.17 * size, 0.28 * size, color, [x, y + 0.27 * size, z], 7);
    return this.cone(0.12 * size, 0.24 * size, color, [x, y + 0.43 * size, z], 7);
  }
  crystal(at: V3, size: number, color: string, lean = 0) { return this.light(new THREE.OctahedronGeometry(1), color, { at, size: [0.09 * size, 0.26 * size, 0.09 * size], turn: [lean, 0, -lean] }); }

  // The rock below and the ground on top (at height 0).
  ground(r: number, depth: number, seed: number, top: string, rock: string, rockDark: string, sides = 14) {
    const rnd = seeded(seed), rings = [[1, 0], [0.93, -0.16], [0.74, -0.42], [0.46, -0.72], [0.2, -0.93], [0, -1.08]];
    const wob = Array.from({ length: sides }, () => 0.88 + rnd() * 0.2);
    const pts = rings.map(([k, y], j) => wob.map((w, i) => {
      const a = (i / sides) * Math.PI * 2, jit = j ? 0.88 + rnd() * 0.26 : 1;
      return new THREE.Vector3(Math.cos(a) * r * k * w * jit, y * depth * (j > 1 ? 0.86 + rnd() * 0.3 : 1), Math.sin(a) * r * k * w * jit);
    }));
    for (let j = 0; j < rings.length - 1; j++) {
      const v: number[] = [];
      for (let i = 0; i < sides; i++) {
        const n = (i + 1) % sides, a = pts[j][i], b = pts[j][n], c = pts[j + 1][i], d = pts[j + 1][n];
        for (const p of [a, b, c, b, d, c]) v.push(p.x, p.y, p.z);
      }
      const g = new THREE.BufferGeometry();
      g.setAttribute("position", new THREE.Float32BufferAttribute(v, 3));
      this.add(g, "#" + new THREE.Color(rock).lerp(new THREE.Color(rockDark), j / 4).getHexString());
    }
    const shape = new THREE.Shape(pts[0].map((p) => new THREE.Vector2(p.x * 1.03, -p.z * 1.03)));
    this.add(new THREE.ExtrudeGeometry(shape, { depth: 0.09, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 1 }), top, { at: [0, -0.12, 0], turn: [-Math.PI / 2, 0, 0] });
    // pebbles that broke off
    for (let i = 0; i < 4; i++) {
      const a = rnd() * 6.28, k = r * (0.75 + rnd() * 0.45);
      this.add(new THREE.IcosahedronGeometry(0.05 + rnd() * 0.07, 0), rock, { at: [Math.cos(a) * k, -depth * (0.55 + rnd() * 0.5), Math.sin(a) * k * 0.6] });
    }
    return this;
  }

  done() {
    const join = (l: THREE.BufferGeometry[]) => { const g = l.length ? mergeGeometries(l) : null; l.forEach((x) => x.dispose()); return g; };
    return { solid: join(this.solid)!, glow: join(this.glow) };
  }
}

// A soft round light, used behind islands and as mist.
let soft: THREE.Texture | null = null;
export function softTexture() {
  if (soft) return soft;
  const c = document.createElement("canvas");
  c.width = c.height = 128;
  const x = c.getContext("2d")!, g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  for (const [at, a] of [[0, 1], [0.25, 0.55], [0.55, 0.16], [1, 0]]) g.addColorStop(at, `rgba(255,255,255,${a})`);
  x.fillStyle = g;
  x.fillRect(0, 0, 128, 128);
  soft = new THREE.CanvasTexture(c);
  return soft;
}
