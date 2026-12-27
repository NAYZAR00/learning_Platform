import type { ReactNode } from "react";
import { locale } from "../i18n/index.js";
import { Icon } from "../academy/icons.jsx";

export type Role = "student" | "instructor" | "admin";
export const ROLE: Record<Role, string> = { student: "Student", instructor: "Instructor", admin: "Administrator" };

export const day = (at: string) => new Date(at).toLocaleDateString(locale, { day: "numeric", month: "short", year: "numeric" });
export const moment = (at: string) => new Date(at).toLocaleString(locale, { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
export const sentence = (e: unknown) => { const m = (e as Error).message; return m.charAt(0).toUpperCase() + m.slice(1) + (/[.!?]$/.test(m) ? "" : "."); };

export function Pager({ page, total, size, onPage, words = ["Newer", "Older"] }: { page: number; total: number; size: number; onPage: (p: number) => void; words?: [string, string] }) {
  const last = Math.max(1, Math.ceil(total / size));
  if (last === 1) return null;
  return (
    <nav className="mt-5 flex items-center justify-center gap-3" aria-label="More of the list">
      <button type="button" className="btn btn-white" disabled={page <= 1} onClick={() => onPage(page - 1)}>{words[0]}</button>
      <span className="text-mute" role="status">Page {page} of {last}</span>
      <button type="button" className="btn btn-white" disabled={page >= last} onClick={() => onPage(page + 1)}>{words[1]}</button>
    </nav>
  );
}

// One choice out of a few, as a row of buttons.
export function Choice<T extends string | number>({ label, value, options, onChange }: { label: string; value: T; options: [T, string][]; onChange: (v: T) => void }) {
  return (
    <div className="lang-switch" role="group" aria-label={label}>
      {options.map(([v, text]) => <button key={v} type="button" aria-pressed={value === v} onClick={() => onChange(v)}>{text}</button>)}
    </div>
  );
}

export function Verdict({ v }: { v: "good" | "changes" | null }) {
  const [icon, text, cls] = v === "good" ? ["check", "Looks good", "bg-green-soft text-green-ink"] : v === "changes" ? ["alert", "Needs changes", "bg-orange-soft text-orange-ink"] : ["clock", "Waiting", "bg-locked text-ink"];
  return <span className={`chip shrink-0 ${cls}`}><Icon name={icon} size={16} /><span>{text}</span></span>;
}

export const Field = ({ id, label, help, children }: { id: string; label: string; help?: string; children: ReactNode }) => (
  <div><label htmlFor={id} className="font-medium">{label}</label>{help && <p id={`${id}-help`} className="text-[15px] text-mute">{help}</p>}<div className="mt-1.5">{children}</div></div>
);
