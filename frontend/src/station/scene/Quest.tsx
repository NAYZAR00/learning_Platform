/** @jsxImportSource react */
import { useEffect, useMemo, useRef } from "react";
import { useFrame, useThree } from "@react-three/fiber";
import * as THREE from "three";
import { Builder, type V3 } from "./build";
import { Academy, Student } from "./Hero";
import { chest, missionIsland } from "./missions";
import { Float, Glow, Made, Stage, Stars } from "./parts";
import type { Quality } from "../useQuality";

// The top of the Practice Missions page: a student stands before a portal, with
// a treasure chest at hand and the missions floating all around.

function Rig({ still }: { still: boolean }) {
  const { camera, size, invalidate } = useThree(), lean = useRef(new THREE.Vector2());
  useEffect(() => { invalidate(); }, [size, invalidate]);
  useFrame(({ pointer }, dt) => {
    if (!still) lean.current.lerp(pointer, 1 - Math.exp(-dt * 2.2));
    const wide = size.width / size.height, x = wide > 1.9 ? 0.25 : 0.1;
    camera.position.set(x + lean.current.x * 0.35, 1.5 + lean.current.y * 0.16, wide > 1.9 ? 10.6 : 11.4);
    camera.lookAt(x, 0.75, 0);
  });
  return null;
}

function Shore({ shadow }: { shadow: boolean }) {
  const made = useMemo(() => {
    const b = new Builder().ground(2.15, 2.6, 83, "#3E7F9E", "#4F4386", "#1D1849", 17);
    for (let i = 0; i < 4; i++) b.tube(0.24 - i * 0.02, 0.05, "#A79EE6", [0.62, 0.02, 0.62 - i * 0.36], 8);
    // the portal's frame
    b.box([1.7, 0.14, 0.55], "#8F88C9", [0.62, 0.07, -0.85]).box([1.35, 0.12, 0.42], "#B9B2E6", [0.62, 0.19, -0.85]);
    b.add(new THREE.TorusGeometry(0.86, 0.12, 8, 28), "#CFC8F5", { at: [0.62, 1.13, -0.85] });
    for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2; b.light(new THREE.OctahedronGeometry(0.07), i % 2 ? "#39D9FF" : "#C6A6FF", { at: [0.62 + Math.cos(a) * 0.87, 1.13 + Math.sin(a) * 0.87, -0.71] }); }
    return b.tree([-1.45, 0, -0.3], 1.8, "#37A880").tree([-1.05, 0, -0.95], 1.4, "#4CC79A").tree([-1.6, 0, 0.5], 1, "#4CC79A").tree([1.75, 0, -0.55], 1.5, "#37A880").tree([1.85, 0, 0.2], 0.9, "#4CC79A")
      .crystal([-0.4, 0.2, -1.05], 1.2, "#A98BFF", 0.12).crystal([1.55, 0.18, 0.95], 0.9, "#39D9FF", -0.12).crystal([-1.2, 0.16, 1.05], 0.8, "#A98BFF", 0.1).done();
  }, []);
  return <Made {...made} shadow={shadow} />;
}

// The light inside the portal turns slowly.
function Portal({ still }: { still: boolean }) {
  const swirl = useRef<THREE.Group>(null!);
  useFrame((_, dt) => { if (!still) swirl.current.rotation.z -= dt * 0.35; });
  const arm = useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: 14 }, (_, i) => { const a = i * 0.34, r = 0.06 + i * 0.05; return new THREE.Vector3(Math.cos(a) * r, Math.sin(a) * r, 0); })), 40, 0.018, 5), []);
  useEffect(() => () => arm.dispose(), [arm]);
  return (
    <group position={[0.62, 1.13, -0.86]}>
      <mesh><circleGeometry args={[0.8, 48]} /><meshBasicMaterial color="#4A35C4" transparent opacity={0.92} toneMapped={false} /></mesh>
      <Glow at={[0, 0, 0.03]} size={1.7} color="#39D9FF" opacity={0.75} />
      <group ref={swirl} position={[0, 0, 0.04]}>{[0, 1, 2, 3].map((i) => <mesh key={i} geometry={arm} rotation={[0, 0, (i / 4) * Math.PI * 2]}><meshBasicMaterial color={i % 2 ? "#D8C6FF" : "#8EF3FF"} toneMapped={false} /></mesh>)}</group>
    </group>
  );
}

function Prize({ shadow }: { shadow: boolean }) {
  const made = useMemo(() => chest("open"), []);
  return <group position={[-0.72, 0, 0.72]} rotation={[0, 0.45, 0]} scale={0.62}><Made {...made} shadow={shadow} /></group>;
}

function Place({ id, at, size, turn, still, seed }: { id: string; at: V3; size: number; turn: number; still: boolean; seed: number }) {
  const made = useMemo(() => missionIsland(id, false), [id]);
  return <group position={at} scale={size} rotation={[0.24, turn, 0]}><Float still={still} seed={seed} reach={0.13}><Made {...made} shadow={false} /></Float></group>;
}

export default function Quest({ quality, still }: { quality: Quality; still: boolean }) {
  const shadow = quality === "high";
  return (
    <Stage quality={quality} still={still} camera={{ fov: 32, position: [0.25, 1.5, 10.6], near: 0.1, far: 60 }}>
      <Rig still={still} />
      <ambientLight intensity={1.35} color="#A9A6FF" />
      <directionalLight position={[-4, 7, 6]} intensity={2.4} color="#FFE9D2" castShadow={shadow} shadow-mapSize={[2048, 2048]} shadow-bias={-0.0006} shadow-normalBias={0.03}
        shadow-camera-left={-6} shadow-camera-right={6} shadow-camera-top={6} shadow-camera-bottom={-6} />
      <pointLight position={[0.8, 1.2, 0.6]} intensity={9} color="#39D9FF" />
      <pointLight position={[-0.7, 0.9, 1.4]} intensity={4} color="#FFC857" />
      <Stars count={shadow ? 300 : 130} box={[36, 15]} z={-11} still={still} size={0.13} />
      <Glow at={[0.9, 1.2, -5]} size={9} color="#6E4BFF" opacity={0.7} />
      <Glow at={[-6, -2.6, -4]} size={[15, 5]} color="#3B4FD8" opacity={0.45} />
      <Glow at={[6, -2.8, -3]} size={[14, 4.6]} color="#7A45D8" opacity={0.5} />
      <group position={[0, -0.62, 0.2]} rotation={[0.1, 0, 0]}>
        <Shore shadow={shadow} />
        <Portal still={still} />
        <Prize shadow={shadow} />
        <group position={[0.35, 0, 0.6]} rotation={[0, 0.25, 0]} scale={0.86}><Student still={still} /></group>
      </group>
      <group position={[-1.6, 2.75, -9]} scale={0.62}><Float still={still} seed={5} reach={0.12}><Academy still={still} shadow={false} /></Float></group>
      <Place id="loops" at={[2.95, 2.15, -2.8]} size={0.66} turn={-0.3} still={still} seed={1} />
      <Place id="functions" at={[3.15, -0.5, -1.6]} size={0.58} turn={-0.4} still={still} seed={3} />
    </Stage>
  );
}
