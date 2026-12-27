import { useEffect, useMemo, useRef } from "react";
import { motion } from "framer-motion";
import gsap from "gsap";
import { BadgeIcon } from "../academy/ui.jsx";
import type { Badge } from "./types";

export interface Win { badges: Badge[]; level: number | null }

const COLORS = ["#4B86E4", "#2F9E6C", "#E3A51C", "#DB7B2E", "#DB5B58"];

// Shown once when the learner comes back with a new achievement or level.
export default function Celebration({ win, onClose }: { win: Win; onClose: () => void }) {
  const box = useRef<HTMLDivElement>(null);
  const bits = useMemo(() => Array.from({ length: 44 }, (_, i) => ({ a: (i / 44) * Math.PI * 2 + Math.random() * 0.2, d: 160 + Math.random() * 260, c: COLORS[i % COLORS.length] })), []);
  useEffect(() => {
    const before = document.activeElement as HTMLElement | null;
    box.current?.querySelector("button")?.focus();
    const key = (e: KeyboardEvent) => { if (e.key === "Escape") onClose(); if (e.key === "Tab") { e.preventDefault(); box.current?.querySelector("button")?.focus(); } };
    addEventListener("keydown", key);
    let ctx: gsap.Context | undefined;
    if (!matchMedia("(prefers-reduced-motion: reduce)").matches) ctx = gsap.context(() => {
      gsap.utils.toArray<HTMLElement>(".st-bit").forEach((el, i) => gsap.fromTo(el, { x: 0, y: 0, scale: 1, opacity: 1 }, { x: Math.cos(bits[i].a) * bits[i].d, y: Math.sin(bits[i].a) * bits[i].d + 60, scale: 0.2, opacity: 0, rotation: 260, duration: 1.7, delay: 0.15, ease: "power3.out" }));
    }, box);
    return () => { removeEventListener("keydown", key); ctx?.revert(); before?.focus?.(); };
  }, []);
  return (
    <motion.div className="st-veil" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onClick={onClose}>
      <motion.div ref={box} role="dialog" aria-modal="true" aria-labelledby="win-h" className="st-win" onClick={(e) => e.stopPropagation()}
        initial={{ scale: 0.8, y: 30 }} animate={{ scale: 1, y: 0 }} exit={{ scale: 0.9 }} transition={{ type: "spring", stiffness: 260, damping: 20 }}>
        {bits.map((b, i) => <i key={i} className="st-bit" style={{ background: b.c }} aria-hidden="true" />)}
        <h2 id="win-h" className="text-2xl font-semibold">{win.badges.length ? (win.badges.length > 1 ? "New achievements" : "New achievement") : `You reached level ${win.level}`}</h2>
        {win.badges.length > 0 && <ul className="mt-5 flex flex-wrap justify-center gap-6">{win.badges.map((b) => <li key={b.id} className="flex w-36 flex-col items-center text-center"><BadgeIcon badge={b} size={84} /><b className="mt-2">{b.title}</b><span className="text-sm text-mute">{b.description}</span></li>)}</ul>}
        {win.badges.length > 0 && win.level && <p className="mt-4">You also reached level {win.level}.</p>}
        <button type="button" className="btn btn-primary mt-6" onClick={onClose}>Keep learning</button>
      </motion.div>
    </motion.div>
  );
}
