import * as THREE from "three";
import { island } from "./islands";
import { chest, islets, missionIsland, type ChestState } from "./missions";

// Takes one picture of each mission's island and of the chests. A page with a
// dozen live 3D scenes would be slow; pictures cost nothing once taken.

const W = 760, H = 330;
const taken = new Map<string, Promise<string>>();
let renderer: THREE.WebGLRenderer | null = null;
let queue: Promise<unknown> = Promise.resolve();
let idle = 0;

function shoot(build: (scene: THREE.Scene) => THREE.Camera, w: number, h: number) {
  const job = queue.then(async () => {
    clearTimeout(idle);
    renderer ||= new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
    renderer.toneMapping = THREE.NoToneMapping;
    renderer.shadowMap.enabled = true;
    renderer.setSize(w, h, false);
    const scene = new THREE.Scene();
    scene.add(new THREE.AmbientLight("#B9B6FF", 1.5));
    const sun = new THREE.DirectionalLight("#FFF1E0", 2.5);
    sun.position.set(-3.5, 6, 5);
    sun.castShadow = true;
    sun.shadow.mapSize.set(1024, 1024);
    sun.shadow.normalBias = 0.03;
    Object.assign(sun.shadow.camera, { left: -3, right: 3, top: 3, bottom: -3 });
    const rim = new THREE.DirectionalLight("#7A5CFF", 1.6);
    rim.position.set(5, -2, 3);
    scene.add(sun, rim);
    renderer.render(scene, build(scene));
    const blob = await new Promise<Blob | null>((r) => renderer!.domElement.toBlob(r, "image/webp", 0.9));
    scene.traverse((o) => { if (o instanceof THREE.Mesh) { o.geometry.dispose(); o.material.dispose(); } });
    // Give the graphics memory back once the last picture is taken.
    idle = window.setTimeout(() => { renderer?.dispose(); renderer?.forceContextLoss(); renderer = null; }, 1500);
    if (!blob) throw new Error("no picture");
    return URL.createObjectURL(blob);
  });
  queue = job.catch(() => {});
  return job;
}

function put(scene: THREE.Scene, made: { solid: THREE.BufferGeometry; glow: THREE.BufferGeometry | null }) {
  const g = new THREE.Group(), solid = new THREE.Mesh(made.solid, new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.75, metalness: 0.05 }));
  solid.castShadow = solid.receiveShadow = true;
  g.add(solid);
  if (made.glow) g.add(new THREE.Mesh(made.glow, new THREE.MeshBasicMaterial({ vertexColors: true })));
  scene.add(g);
  return g;
}

function once(key: string, take: () => Promise<string>) {
  let p = taken.get(key);
  if (!p) taken.set(key, (p = take()));
  return p;
}

export const missionShot = (id: string, locked: boolean) => once(`${id}:${locked}`, () => landscape(missionIsland(id, locked), locked));
// The world a course belongs to, as on the Learning World.
export const worldShot = (id: string, locked: boolean) => once(`world:${id}:${locked}`, () => landscape(island(id, locked), locked, 1.12));

const landscape = (made: Parameters<typeof put>[1], locked: boolean, size = 1) => shoot((scene) => {
  const main = put(scene, made);
  main.rotation.y = -0.18; main.scale.setScalar(size);
  const rocks: [number, number, number, number][] = [[-2.45, 0.35, -1.6, 0.8], [2.35, 0.1, -1.9, 0.72], [1.75, -0.95, -0.3, 0.36], [-1.95, -0.85, -0.4, 0.36]];
  rocks.forEach(([x, y, z, s], i) => { const g = put(scene, islets(locked)); g.position.set(x, y, z); g.scale.setScalar(s); g.rotation.y = i * 1.7; });
  const cam = new THREE.PerspectiveCamera(27, W / H, 0.1, 40);
  cam.position.set(0, 2.55, 6.1);
  cam.lookAt(0, 0.2, 0);
  return cam;
}, W, H);

export const chestShot = (state: ChestState) => once(`chest:${state}`, () => shoot((scene) => {
  put(scene, chest(state)).rotation.y = -0.42;
  const cam = new THREE.PerspectiveCamera(26, 1, 0.1, 40);
  cam.position.set(0, 1.85, 3.7);
  cam.lookAt(0, 0.46, 0);
  return cam;
}, 280, 280));
