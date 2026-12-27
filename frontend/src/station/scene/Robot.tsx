/** @jsxImportSource react */
import { useMemo, useRef } from "react";
import { useFrame, type ThreeEvent } from "@react-three/fiber";
import { RoundedBox } from "@react-three/drei";
import * as THREE from "three";

export type Mood = "idle" | "wave" | "cheer" | "think";

interface Props { mood: Mood; still: boolean; onClick: () => void }

const SHELL = { color: "#dfe9f7", metalness: 0.05, roughness: 0.45 };
const JOINT = { color: "#4A5F85", metalness: 0.2, roughness: 0.5 };

// Pip, the academy's robot: a rounded head with a screen for a face, two
// braces on the chest, and hands that float beside the body.
export default function Robot({ mood, still, onClick }: Props) {
  const root = useRef<THREE.Group>(null!);
  const head = useRef<THREE.Group>(null!);
  const eyes = useRef<THREE.Group>(null!);
  const left = useRef<THREE.Group>(null!);
  const right = useRef<THREE.Group>(null!);
  const tip = useRef<THREE.MeshBasicMaterial>(null!);
  const smile = useMemo(() => new THREE.TorusGeometry(0.13, 0.022, 8, 24, Math.PI * 0.8), []);
  const brace = useMemo(() => {
    const s = (sign: number) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0.06, 0.13], [0.01, 0.11], [0.01, 0.04], [-0.045, 0], [0.01, -0.04], [0.01, -0.11], [0.06, -0.13]]
      .map(([x, y]) => new THREE.Vector3(x * sign, y, 0))), 32, 0.016, 8);
    return [s(1), s(-1)];
  }, []);

  useFrame(({ clock, pointer }, dt) => {
    if (still) return;
    const t = clock.elapsedTime, k = 1 - Math.exp(-dt * 6);
    const cheer = mood === "cheer", wave = mood === "wave", think = mood === "think";
    root.current.position.y = THREE.MathUtils.lerp(root.current.position.y, Math.sin(t * 1.4) * 0.05 + (cheer ? Math.abs(Math.sin(t * 6)) * 0.25 : 0), k);
    root.current.rotation.y = THREE.MathUtils.lerp(root.current.rotation.y, pointer.x * 0.18, k);
    head.current.rotation.y = THREE.MathUtils.lerp(head.current.rotation.y, pointer.x * 0.45, k);
    head.current.rotation.x = THREE.MathUtils.lerp(head.current.rotation.x, think ? -0.18 : 0.06 - pointer.y * 0.18, k);
    head.current.rotation.z = THREE.MathUtils.lerp(head.current.rotation.z, think ? 0.14 : Math.sin(t * 0.7) * 0.03, k);
    const blink = t % 3.7 < 0.13 ? 0.1 : cheer ? 0.45 : 1;
    eyes.current.scale.y = THREE.MathUtils.lerp(eyes.current.scale.y, blink, 1 - Math.exp(-dt * 30));
    const up = cheer || wave;
    right.current.position.y = THREE.MathUtils.lerp(right.current.position.y, up ? 0.42 : -0.12 + Math.sin(t * 1.4 + 1) * 0.03, k);
    right.current.rotation.z = THREE.MathUtils.lerp(right.current.rotation.z, up ? 2.5 + Math.sin(t * 9) * 0.35 : 0.25, 1 - Math.exp(-dt * 12));
    left.current.position.y = THREE.MathUtils.lerp(left.current.position.y, cheer ? 0.42 : -0.12 + Math.sin(t * 1.4) * 0.03, k);
    left.current.rotation.z = THREE.MathUtils.lerp(left.current.rotation.z, cheer ? -2.5 - Math.sin(t * 9) * 0.35 : -0.25, 1 - Math.exp(-dt * 12));
    tip.current.color.setStyle(think && Math.sin(t * 8) > 0 ? "#F0C562" : "#00F5FF");
  });

  const click = (e: ThreeEvent<MouseEvent>) => { e.stopPropagation(); onClick(); };
  return (
    <group ref={root} onClick={click} onPointerOver={() => { document.body.style.cursor = "pointer"; }} onPointerOut={() => { document.body.style.cursor = ""; }}>
      <group ref={head} position={[0, 0.62, 0]}>
        <RoundedBox args={[1.12, 0.84, 0.82]} radius={0.3} smoothness={6}><meshStandardMaterial {...SHELL} /></RoundedBox>
        <RoundedBox args={[0.92, 0.58, 0.2]} radius={0.1} smoothness={5} position={[0, 0, 0.35]}><meshStandardMaterial color="#071225" metalness={0.6} roughness={0.15} /></RoundedBox>
        <group ref={eyes} position={[0, 0.06, 0.46]}>
          {[-0.2, 0.2].map((x) => <mesh key={x} position={[x, 0, 0]}><capsuleGeometry args={[0.062, 0.09, 6, 16]} /><meshBasicMaterial color="#00F5FF" toneMapped={false} /></mesh>)}
        </group>
        <mesh geometry={smile} position={[0, -0.07, 0.46]} rotation={[0, 0, Math.PI * 1.1]}><meshBasicMaterial color="#00F5FF" toneMapped={false} /></mesh>
        {[-1, 1].map((s) => (
          <group key={s} position={[s * 0.58, 0, 0]} rotation={[0, 0, Math.PI / 2]}>
            <mesh><cylinderGeometry args={[0.2, 0.2, 0.12, 28]} /><meshStandardMaterial {...JOINT} /></mesh>
            <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, -s * 0.065, 0]}><torusGeometry args={[0.13, 0.014, 8, 32]} /><meshBasicMaterial color="#7FAAF5" toneMapped={false} /></mesh>
          </group>
        ))}
        <mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.018, 0.028, 0.2, 10]} /><meshStandardMaterial {...JOINT} /></mesh>
        <mesh position={[0, 0.64, 0]}><sphereGeometry args={[0.062, 20, 20]} /><meshBasicMaterial ref={tip} color="#00F5FF" toneMapped={false} /></mesh>
      </group>
      <mesh position={[0, 0.17, 0]}><cylinderGeometry args={[0.13, 0.17, 0.12, 24]} /><meshStandardMaterial {...JOINT} /></mesh>
      <mesh position={[0, -0.18, 0]} scale={[1, 1, 0.84]}><capsuleGeometry args={[0.37, 0.22, 10, 32]} /><meshStandardMaterial {...SHELL} /></mesh>
      <group position={[0, -0.14, 0.325]}>
        <mesh geometry={brace[0]} position={[-0.09, 0, 0]}><meshBasicMaterial color="#00BFFF" toneMapped={false} /></mesh>
        <mesh geometry={brace[1]} position={[0.09, 0, 0]}><meshBasicMaterial color="#00BFFF" toneMapped={false} /></mesh>
      </group>
      <mesh position={[0, -0.72, 0]} rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.2, 0.2, 28, 1, true]} /><meshStandardMaterial {...JOINT} side={THREE.DoubleSide} /></mesh>
      {([[left, -1], [right, 1]] as const).map(([ref, s]) => (
        <group key={s} ref={ref} position={[s * 0.64, -0.12, 0.08]} rotation={[0, 0, s * 0.25]}>
          <mesh position={[0, -0.05, 0]}><capsuleGeometry args={[0.095, 0.2, 8, 20]} /><meshStandardMaterial {...SHELL} /></mesh>
          <mesh position={[0, 0.08, 0]} rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.1, 0.018, 8, 28]} /><meshBasicMaterial color="#7FAAF5" toneMapped={false} /></mesh>
          <mesh position={[0, -0.26, 0]}><sphereGeometry args={[0.115, 24, 20]} /><meshStandardMaterial {...JOINT} /></mesh>
        </group>
      ))}
    </group>
  );
}
