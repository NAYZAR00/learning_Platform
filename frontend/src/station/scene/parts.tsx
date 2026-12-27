/** @jsxImportSource react */
import { useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { Canvas, useFrame } from "@react-three/fiber";
import { PerformanceMonitor } from "@react-three/drei";
import * as THREE from "three";
import { seeded, softTexture, type V3 } from "./build";
import type { Quality } from "../useQuality";

// Light that only adds colour. Three's own additive blending also makes the
// see-through canvas more solid, which shows as a dark disc around each glow.
const LIGHT = { transparent: true, depthWrite: false, toneMapped: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.SrcAlphaFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor } as const;

// Parts shared by the welcome scene and the Learning World.

export function Stage({ quality, still, label, camera, ortho = false, children }: { quality: Quality; still: boolean; label?: string; camera: object; ortho?: boolean; children: ReactNode }) {
  const holder = useRef<HTMLDivElement>(null);
  const [visible, setVisible] = useState(true);
  const [dpr, setDpr] = useState(Math.min(devicePixelRatio, quality === "high" ? 1.75 : 1.4));
  // Nothing is drawn while the scene is scrolled away.
  useEffect(() => {
    const io = new IntersectionObserver(([e]) => setVisible(e.isIntersecting));
    io.observe(holder.current!);
    return () => { io.disconnect(); document.body.style.cursor = ""; };
  }, []);
  return (
    <div ref={holder} className="absolute inset-0" role={label ? "img" : undefined} aria-label={label} aria-hidden={label ? undefined : true}>
      <Canvas flat orthographic={ortho} shadows={quality === "high"} dpr={dpr} frameloop={!visible ? "never" : still ? "demand" : "always"} camera={camera} gl={{ antialias: true, alpha: true }}>
        <PerformanceMonitor onDecline={() => setDpr(1)} />
        {children}
      </Canvas>
    </div>
  );
}

export function Made({ solid, glow, shadow }: { solid: THREE.BufferGeometry; glow: THREE.BufferGeometry | null; shadow: boolean }) {
  useEffect(() => () => { solid.dispose(); glow?.dispose(); }, [solid, glow]);
  return (
    <>
      <mesh geometry={solid} castShadow={shadow} receiveShadow={shadow}><meshStandardMaterial vertexColors flatShading roughness={0.75} metalness={0.05} /></mesh>
      {glow && <mesh geometry={glow}><meshBasicMaterial vertexColors toneMapped={false} /></mesh>}
    </>
  );
}

export function Glow({ at, size, color, opacity = 0.5 }: { at: V3; size: number | [number, number]; color: string; opacity?: number }) {
  const map = useMemo(softTexture, []);
  const [w, h] = typeof size === "number" ? [size, size] : size;
  return <sprite position={at} scale={[w, h, 1]}><spriteMaterial map={map} color={color} opacity={opacity} {...LIGHT} /></sprite>;
}

// Rises and sinks slowly.
export function Float({ still, seed, reach = 0.06, children }: { still: boolean; seed: number; reach?: number; children: ReactNode }) {
  const ref = useRef<THREE.Group>(null!);
  useFrame(({ clock }) => { if (!still) ref.current.position.y = Math.sin(clock.elapsedTime * 0.7 + seed * 1.7) * reach; });
  return <group ref={ref}>{children}</group>;
}

export function Stars({ count, box, z, still, size = 0.05 }: { count: number; box: [number, number]; z: number; still: boolean; size?: number }) {
  const ref = useRef<THREE.Points>(null!);
  const map = useMemo(softTexture, []);
  const geo = useMemo(() => {
    const rnd = seeded(count), pos = new Float32Array(count * 3), col = new Float32Array(count * 3), tint = ["#FFFFFF", "#C2B8FF", "#8EE9FF"].map((c) => new THREE.Color(c));
    for (let i = 0; i < count; i++) {
      pos.set([(rnd() - 0.5) * box[0], (rnd() - 0.5) * box[1], z - rnd()], i * 3);
      tint[Math.floor(rnd() * 3)].clone().multiplyScalar(0.35 + rnd() * 0.65).toArray(col, i * 3);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    g.setAttribute("color", new THREE.BufferAttribute(col, 3));
    return g;
  }, [count, box[0], box[1], z]);
  useEffect(() => () => geo.dispose(), [geo]);
  // The stars are far away, so they move less than the pointer.
  useFrame(({ pointer }, dt) => {
    if (still) return;
    const k = 1 - Math.exp(-dt * 2);
    ref.current.position.x += (pointer.x * -0.18 - ref.current.position.x) * k;
    ref.current.position.y += (pointer.y * -0.1 - ref.current.position.y) * k;
  });
  return <points ref={ref} geometry={geo}><pointsMaterial map={map} vertexColors size={size} sizeAttenuation {...LIGHT} /></points>;
}
