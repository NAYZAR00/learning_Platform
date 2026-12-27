/** @jsxImportSource react */
import { useEffect, useMemo, useRef } from "react";
import { useFrame, useThree } from "@react-three/fiber";
import * as THREE from "three";
import type { V3 } from "./build";
import { island } from "./islands";
import { Float, Glow, Made, Stage, Stars } from "./parts";
import type { Quality } from "../useQuality";
import type { Spot, Way } from "../world";

const TILT = 0.52; // how far we look down on the islands
const LIGHT = { done: "#42D99A", here: "#9A6BFF", open: "#39D9FF", locked: "#3A4675" };

// The camera shows exactly `width` by `height` units, so that a place in the
// scene and a percentage on the page are the same point.
function Fit({ width, height }: { width: number; height: number }) {
  const { camera, size, invalidate } = useThree();
  useEffect(() => {
    const c = camera as THREE.OrthographicCamera;
    c.zoom = Math.min(size.width / width, size.height / height);
    c.position.set(0, 0, 20);
    c.lookAt(0, 0, 0);
    c.updateProjectionMatrix();
    invalidate();
  }, [camera, size, width, height, invalidate]);
  return null;
}

function Isle({ spot, still, shadow, active }: { spot: Spot; still: boolean; shadow: boolean; active: boolean }) {
  const made = useMemo(() => island(spot.id, spot.state === "locked"), [spot.id, spot.state === "locked"]);
  const grow = useRef<THREE.Group>(null!);
  const { invalidate } = useThree();
  useEffect(() => { if (still) { grow.current.scale.setScalar(active ? 1.07 : 1); invalidate(); } }, [active, still, invalidate]);
  useFrame(({ clock }, dt) => {
    if (still) return;
    const g = grow.current, k = 1 - Math.exp(-dt * 7);
    g.scale.setScalar(g.scale.x + ((active ? 1.07 : 1) - g.scale.x) * k);
    g.rotation.y = Math.sin(clock.elapsedTime * 0.25 + spot.x) * 0.1;
  });
  const color = LIGHT[spot.state], strong = spot.state === "here" || active;
  return (
    <group position={[spot.x, spot.y, 0]} scale={spot.size}>
      <Glow at={[0, -0.15, -3]} size={strong ? 5.2 : 4.2} color={color} opacity={spot.state === "locked" ? 0.2 : strong ? 0.6 : 0.32} />
      <Float still={still} seed={spot.x + spot.y}>
        <group rotation={[TILT, 0, 0]}>
          <group ref={grow}><Made {...made} shadow={shadow} />{spot.state !== "locked" && <Halo color={color} strong={strong} still={still} />}</group>
        </group>
      </Float>
    </group>
  );
}

// The ring of light around an island that is open.
function Halo({ color, strong, still }: { color: string; strong: boolean; still: boolean }) {
  const mat = useRef<THREE.MeshBasicMaterial>(null!);
  useFrame(({ clock }) => { if (!still) mat.current.opacity = strong ? 0.75 + Math.sin(clock.elapsedTime * 2) * 0.2 : 0.4; });
  return <mesh position={[0, -0.1, 0]} rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[1.5, strong ? 0.022 : 0.012, 6, 64]} /><meshBasicMaterial ref={mat} color={color} transparent opacity={strong ? 0.9 : 0.4} toneMapped={false} /></mesh>;
}

// A path of light between two islands, with sparks running along it once open.
function Path({ way, still }: { way: Way; still: boolean }) {
  const { from: a, to: b } = way, open = way.state !== "locked", color = LIGHT[way.state === "locked" ? "locked" : way.state === "done" ? "done" : "open"];
  const curve = useMemo(() => {
    const p = new THREE.Vector3(a.x, a.y - 0.05, -2), q = new THREE.Vector3(b.x, b.y - 0.05, -2), mid = p.clone().lerp(q, 0.5), d = q.clone().sub(p);
    mid.add(new THREE.Vector3(-d.y, d.x, 0).multiplyScalar(way.bend));
    return new THREE.QuadraticBezierCurve3(p, mid, q);
  }, [a.x, a.y, b.x, b.y, way.bend]);
  const line = useMemo(() => new THREE.TubeGeometry(curve, 40, open ? 0.028 : 0.018, 6), [curve, open]);
  useEffect(() => () => line.dispose(), [line]);
  const sparks = useRef<THREE.Group>(null!);
  useFrame(({ clock }) => { sparks.current?.children.forEach((s, i) => curve.getPoint(((still ? 0 : clock.elapsedTime * 0.09) + i / 3) % 1, s.position)); });
  return (
    <>
      <mesh geometry={line}><meshBasicMaterial color={color} transparent opacity={open ? 0.65 : 0.8} toneMapped={false} /></mesh>
      {open && <group ref={sparks}>{[0, 1, 2].map((i) => <Glow key={i} at={[a.x, a.y, -2]} size={0.42} color={color} opacity={1} />)}</group>}
    </>
  );
}

export interface WorldProps { spots: Spot[]; ways: Way[]; width: number; height: number; active: string; quality: Quality; still: boolean }

export default function World({ spots, ways, width, height, active, quality, still }: WorldProps) {
  const shadow = quality === "high", mist: [V3, [number, number], string, number][] = [
    [[-width * 0.3, -height * 0.36, -6], [width * 0.6, height * 0.42], "#5A3FD0", 0.4], [[width * 0.28, -height * 0.4, -6], [width * 0.6, height * 0.36], "#2A6FD8", 0.36], [[width * 0.12, height * 0.34, -7], [width * 0.7, height * 0.5], "#6B3FD0", 0.3],
  ];
  return (
    <Stage quality={quality} still={still} ortho camera={{ position: [0, 0, 20], near: 0.1, far: 60 }}>
      <Fit width={width} height={height} />
      <ambientLight intensity={1.45} color="#B9B6FF" />
      <directionalLight position={[-5, 9, 9]} intensity={2.5} color="#FFF1E0" castShadow={shadow} shadow-mapSize={[2048, 2048]} shadow-bias={-0.0008} shadow-normalBias={0.03}
        shadow-camera-left={-width / 2} shadow-camera-right={width / 2} shadow-camera-top={height / 2 + 1} shadow-camera-bottom={-height / 2 - 1} />
      <directionalLight position={[6, -6, 5]} intensity={1.5} color="#7A5CFF" />
      <Stars count={quality === "high" ? 260 : 120} box={[width * 1.1, height * 1.1]} z={-8} still={still} size={3.2} />
      {mist.map(([at, size, color, opacity], i) => <Glow key={i} at={at} size={size} color={color} opacity={opacity} />)}
      {ways.map((w) => <Path key={w.from.id + w.to.id} way={w} still={still} />)}
      {spots.map((s) => <Isle key={s.id} spot={s} still={still} shadow={shadow} active={active === s.id} />)}
    </Stage>
  );
}
