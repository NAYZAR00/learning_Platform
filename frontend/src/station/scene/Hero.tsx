/** @jsxImportSource react */
import { useEffect, useMemo, useRef } from "react";
import { useFrame, useThree } from "@react-three/fiber";
import { RoundedBox } from "@react-three/drei";
import * as THREE from "three";
import { Builder } from "./build";
import { academyIsland, island } from "./islands";
import { Float, Glow, Made, Stage, Stars } from "./parts";
import Robot, { type Mood } from "./Robot";
import type { Quality } from "../useQuality";

// The welcome scene: a student on a cliff looks across at the academy, which
// floats among the clouds. Pip keeps the student company.

function Rig({ still }: { still: boolean }) {
  const { camera, size, invalidate } = useThree();
  const lean = useRef(new THREE.Vector2());
  useEffect(() => { invalidate(); }, [size, invalidate]);
  useFrame(({ pointer }, dt) => {
    if (!still) lean.current.lerp(pointer, 1 - Math.exp(-dt * 2.2));
    // On a phone the text is below the scene, so the view centres on it. On
    // wider windows the scene sits to the right of the text.
    const wide = size.width / size.height, x = wide > 1.7 ? -1 - Math.max(0, wide - 1.9) * 1.2 : 0.75;
    camera.position.set(x + lean.current.x * 0.35, 1.15 + lean.current.y * 0.16, wide > 1.7 ? 9.4 : 10.8);
    camera.lookAt(x, 0.85, 0);
  });
  return null;
}

const cloth = { roughness: 0.85, metalness: 0 };
export function Student({ still }: { still: boolean }) {
  const head = useRef<THREE.Group>(null!), body = useRef<THREE.Group>(null!);
  useFrame(({ clock }) => {
    if (still) return;
    const t = clock.elapsedTime;
    body.current.scale.y = 1 + Math.sin(t * 1.6) * 0.008;
    head.current.rotation.y = -0.35 + Math.sin(t * 0.45) * 0.09;
    head.current.rotation.x = -0.14 + Math.sin(t * 0.6) * 0.03;
  });
  // Seen from behind, turned a little towards the island.
  return (
    <group rotation={[0, -0.5, 0]}>
      <group ref={body}>
        {[-0.13, 0.13].map((x) => (
          <group key={x}>
            <mesh position={[x, 0.36, 0]} castShadow><capsuleGeometry args={[0.095, 0.5, 6, 14]} /><meshStandardMaterial color="#27305C" {...cloth} /></mesh>
            <mesh position={[x, 0.05, -0.04]} scale={[1, 0.62, 1.5]} castShadow><sphereGeometry args={[0.115, 16, 12]} /><meshStandardMaterial color="#F3F5FF" {...cloth} /></mesh>
          </group>
        ))}
        <mesh position={[0, 0.98, 0]} scale={[1, 1, 0.74]} castShadow><capsuleGeometry args={[0.27, 0.42, 8, 24]} /><meshStandardMaterial color="#7A55F0" {...cloth} /></mesh>
        <mesh position={[0, 1.36, 0.06]} rotation={[1.25, 0, 0]}><torusGeometry args={[0.15, 0.07, 10, 24]} /><meshStandardMaterial color="#6A45E0" {...cloth} /></mesh>
        {/* backpack */}
        <RoundedBox args={[0.42, 0.56, 0.22]} radius={0.09} smoothness={4} position={[0, 0.98, 0.27]} castShadow><meshStandardMaterial color="#2F7BE8" {...cloth} /></RoundedBox>
        <RoundedBox args={[0.3, 0.22, 0.1]} radius={0.045} smoothness={4} position={[0, 0.86, 0.39]}><meshStandardMaterial color="#4A97FF" {...cloth} /></RoundedBox>
        <mesh position={[0, 1.12, 0.385]}><boxGeometry args={[0.18, 0.025, 0.01]} /><meshBasicMaterial color="#8EF3FF" toneMapped={false} /></mesh>
        {/* one arm rests, the other holds a laptop */}
        <mesh position={[-0.33, 0.93, 0]} rotation={[0, 0, -0.16]} castShadow><capsuleGeometry args={[0.075, 0.46, 6, 14]} /><meshStandardMaterial color="#7A55F0" {...cloth} /></mesh>
        <mesh position={[-0.38, 0.63, 0]}><sphereGeometry args={[0.075, 16, 12]} /><meshStandardMaterial color="#C98B66" {...cloth} /></mesh>
        <mesh position={[0.33, 0.96, 0]} rotation={[0.3, 0, 0.2]} castShadow><capsuleGeometry args={[0.075, 0.4, 6, 14]} /><meshStandardMaterial color="#7A55F0" {...cloth} /></mesh>
        <RoundedBox args={[0.05, 0.3, 0.42]} radius={0.02} smoothness={3} position={[0.42, 0.74, -0.06]} rotation={[0.1, 0, 0.06]} castShadow><meshStandardMaterial color="#C5CDEB" metalness={0.4} roughness={0.35} /></RoundedBox>
      </group>
      <group ref={head} position={[0, 1.62, 0]}>
        <mesh castShadow><sphereGeometry args={[0.215, 28, 22]} /><meshStandardMaterial color="#C98B66" {...cloth} /></mesh>
        <mesh position={[0, 0.045, 0.03]} scale={[1.08, 1.02, 1.05]} castShadow><sphereGeometry args={[0.225, 28, 22, 0, Math.PI * 2, 0, 1.9]} /><meshStandardMaterial color="#231A33" roughness={0.6} /></mesh>
        {([[0.1, 0.2, -0.06], [-0.1, 0.21, 0], [0, 0.23, 0.08], [0.13, 0.13, 0.13], [-0.14, 0.12, 0.12], [0, -0.05, 0.19]] as const).map((p, i) => <mesh key={i} position={[...p]}><icosahedronGeometry args={[0.095, 2]} /><meshStandardMaterial color="#231A33" roughness={0.6} /></mesh>)}
        {/* headphones */}
        <mesh rotation={[0, 0, 0]}><torusGeometry args={[0.255, 0.022, 8, 32, Math.PI]} /><meshStandardMaterial color="#F3F5FF" roughness={0.4} /></mesh>
        {[-1, 1].map((s) => <mesh key={s} position={[s * 0.25, -0.01, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.082, 0.082, 0.07, 20]} /><meshStandardMaterial color="#39D9FF" roughness={0.4} emissive="#39D9FF" emissiveIntensity={0.35} /></mesh>)}
      </group>
    </group>
  );
}

function Cliff({ shadow }: { shadow: boolean }) {
  const made = useMemo(() => new Builder().ground(1.55, 2.3, 63, "#3E7F86", "#4F4386", "#1D1849", 13)
    .tree([-1.02, 0, 0.1], 1.5, "#37A880").tree([-0.72, 0, -0.55], 1.1, "#4CC79A").tree([-0.85, 0, 0.75], 0.8, "#4CC79A")
    .crystal([1.12, 0.18, 0.35], 1, "#A98BFF", 0.15).crystal([0.98, 0.13, 0.55], 0.7, "#39D9FF", -0.15).done(), []);
  return <Made {...made} shadow={shadow} />;
}

export function Academy({ still, shadow }: { still: boolean; shadow: boolean }) {
  const made = useMemo(academyIsland, []);
  const ring = useRef<THREE.Group>(null!);
  useFrame((_, dt) => { if (!still) ring.current.rotation.y += dt * 0.12; });
  return (
    <group rotation={[0.16, -0.32, 0]}>
      <Made {...made} shadow={shadow} />
      <group ref={ring} position={[0, 1, 0]}>
        <mesh rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[2.75, 0.012, 6, 96]} /><meshBasicMaterial color="#9A7BFF" transparent opacity={0.75} toneMapped={false} /></mesh>
        {[0, 1, 2, 3, 4].map((i) => { const a = (i / 5) * Math.PI * 2; return <mesh key={i} position={[Math.cos(a) * 2.75, 0, Math.sin(a) * 2.75]}><octahedronGeometry args={[0.1]} /><meshBasicMaterial color={i % 2 ? "#39D9FF" : "#C2A6FF"} toneMapped={false} /></mesh>; })}
      </group>
    </group>
  );
}

function Small({ id, shadow }: { id: string; shadow: boolean }) {
  const made = useMemo(() => island(id, false), [id]);
  return <Made {...made} shadow={shadow} />;
}

export default function Hero({ mood, quality, still, onRobot }: { mood: Mood; quality: Quality; still: boolean; onRobot: () => void }) {
  const shadow = quality === "high";
  return (
    <Stage quality={quality} still={still} camera={{ fov: 32, position: [0, 1.1, 9.4], near: 0.1, far: 60 }}>
      <Rig still={still} />
      <ambientLight intensity={1.35} color="#A9A6FF" />
      <directionalLight position={[-4, 7, 6]} intensity={2.4} color="#FFE9D2" castShadow={shadow} shadow-mapSize={[2048, 2048]} shadow-bias={-0.0006} shadow-normalBias={0.03}
        shadow-camera-left={-7} shadow-camera-right={7} shadow-camera-top={6} shadow-camera-bottom={-6} />
      <pointLight position={[2, 1.4, -1.5]} intensity={18} color="#8A6BFF" />
      <pointLight position={[-1.2, 0.6, 1.4]} intensity={6} color="#39D9FF" />
      <Stars count={shadow ? 320 : 140} box={[34, 14]} z={-11} still={still} size={0.13} />
      {/* a moon behind the academy, and light among the clouds */}
      <mesh position={[4.3, 3.1, -9]}><circleGeometry args={[1.9, 64]} /><meshBasicMaterial color="#5B49B8" transparent opacity={0.55} /></mesh>
      <Glow at={[4.3, 3.1, -9.2]} size={9} color="#7A5CFF" opacity={0.6} />
      <Glow at={[2.1, 0.5, -5]} size={9.5} color="#6E4BFF" opacity={0.65} />
      <Glow at={[-5, -2.4, -4]} size={[14, 5]} color="#3B4FD8" opacity={0.45} />
      <Glow at={[4, -2.7, -3]} size={[13, 4.4]} color="#7A45D8" opacity={0.5} />
      <group position={[2.25, 0.35, -2.4]}><Float still={still} seed={1} reach={0.09}><Academy still={still} shadow={shadow} /></Float></group>
      <group position={[5.6, 1.7, -5]} scale={0.6} rotation={[0.2, -0.3, 0]}><Float still={still} seed={4} reach={0.16}><Small id="data" shadow={false} /></Float></group>
      <group position={[-0.9, 3.0, -6]} scale={0.55} rotation={[0.2, 0.3, 0]}><Float still={still} seed={2} reach={0.16}><Small id="math" shadow={false} /></Float></group>
      <group position={[-1.0, -1.15, 1.2]} rotation={[0.08, 0, 0]}>
        <Cliff shadow={shadow} />
        <group position={[0.18, 0, 0.1]}><Student still={still} /></group>
        <group position={[-0.66, 1.0, 0.5]} scale={0.42} rotation={[0, 0.5, 0]}><Robot mood={mood} still={still} onClick={onRobot} /></group>
      </group>
    </Stage>
  );
}
