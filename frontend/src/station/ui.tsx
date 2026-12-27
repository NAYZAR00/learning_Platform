import { useRef, type ReactNode } from "react";
import { motion } from "framer-motion";
import { ChevronRight, type LucideIcon } from "lucide-react";
import { Link } from "../router.jsx";
import type { Suggestion } from "./types";

export function Meter({ value, max, label, color = "var(--color-green)", className = "" }: { value: number; max: number; label: string; color?: string; className?: string }) {
  const pct = max > 0 ? Math.min(100, (value / max) * 100) : 0;
  return (
    <div className={`st-meter ${className}`} role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={max} aria-valuenow={Math.min(value, max)}>
      <motion.span style={{ background: color }} initial={{ width: 0 }} animate={{ width: `${pct}%` }} transition={{ duration: 0.9, ease: "easeOut" }} />
    </div>
  );
}

export interface Tab<T extends string> { id: T; label: string; icon: LucideIcon }

// Tabs with arrow-key movement. The panel below gets `panel-<name>`.
export function Tabs<T extends string>({ name, label, tabs, value, onChange }: { name: string; label: string; tabs: Tab<T>[]; value: T; onChange: (id: T) => void }) {
  const list = useRef<HTMLDivElement>(null);
  const move = (by: number) => {
    const i = (tabs.findIndex((t) => t.id === value) + by + tabs.length) % tabs.length;
    onChange(tabs[i].id);
    list.current?.querySelectorAll<HTMLButtonElement>("[role=tab]")[i]?.focus();
  };
  return (
    <div ref={list} role="tablist" aria-label={label} className="st-tabs" onKeyDown={(e) => {
      if (e.key === "ArrowRight") { e.preventDefault(); move(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); move(-1); }
    }}>
      {tabs.map((t) => {
        const on = t.id === value;
        return (
          <button key={t.id} type="button" role="tab" id={`tab-${name}-${t.id}`} aria-selected={on} aria-controls={`panel-${name}`} tabIndex={on ? 0 : -1} onClick={() => onChange(t.id)}>
            {on && <motion.i layoutId={`tab-${name}`} className="st-tab-on" transition={{ type: "spring", stiffness: 420, damping: 34 }} />}
            <t.icon size={20} aria-hidden="true" /><span>{t.label}</span>
          </button>
        );
      })}
    </div>
  );
}

// The body of a tabbed panel; new content slides in from the side it belongs to.
export function TabBody({ name, tab, children }: { name: string; tab: string; children: ReactNode }) {
  return (
    <motion.div key={tab} role="tabpanel" id={`panel-${name}`} aria-labelledby={`tab-${name}-${tab}`} className="st-body"
      initial={{ opacity: 0, x: 14 }} animate={{ opacity: 1, x: 0 }} transition={{ duration: 0.22 }}>
      {children}
    </motion.div>
  );
}

// Something to do next, with the reason for it.
export function SuggestionRow({ s }: { s: Suggestion }) {
  return (
    <Link to={s.to} className="st-row">
      <span className="min-w-0 flex-1">
        <span className="block font-semibold">{s.kind === "review" ? <>Review: <span className="font-semibold">{s.title}</span></> : s.title}</span>
        <span className="block text-[15px] text-mute"><span>{s.where}</span>. <span>{s.reason}</span></span>
      </span>
      <ChevronRight size={18} className="shrink-0 text-mute" aria-hidden="true" />
    </Link>
  );
}
