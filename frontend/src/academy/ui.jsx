import { useId } from "react";
import { Icon } from "./icons.jsx";
import { lang, locale } from "../i18n/index.js";

// Unit colours. Class names are written out in full so Tailwind can find them.
export const UNIT = {
  green: { bg: "bg-green", edge: "border-green-dark", soft: "bg-green-soft", ink: "text-green-ink", hex: "var(--color-green)", dark: "var(--color-green-dark)" },
  blue: { bg: "bg-blue", edge: "border-blue-dark", soft: "bg-blue-soft", ink: "text-blue-ink", hex: "var(--color-blue)", dark: "var(--color-blue-dark)" },
  orange: { bg: "bg-orange", edge: "border-orange-dark", soft: "bg-orange-soft", ink: "text-orange-ink", hex: "var(--color-orange)", dark: "var(--color-orange-dark)" },
  red: { bg: "bg-red", edge: "border-red-dark", soft: "bg-red-soft", ink: "text-red-ink", hex: "var(--color-red)", dark: "var(--color-red-dark)" },
  yellow: { bg: "bg-yellow", edge: "border-yellow-dark", soft: "bg-yellow-soft", ink: "text-yellow-ink", hex: "var(--color-yellow)", dark: "var(--color-yellow-dark)" },
};

export const KIND = {
  lesson: { icon: "star", label: "Lesson" },
  challenge: { icon: "code", label: "Coding challenge" },
  checkpoint: { icon: "flag", label: "Checkpoint" },
};

export function Bar({ value, max, color = "bg-green", label, className = "" }) {
  const pct = max > 0 ? Math.min(100, (value / max) * 100) : 0;
  return (
    <div className={`bar ${className}`} role="progressbar" aria-valuemin={0} aria-valuemax={max} aria-valuenow={Math.min(value, max)} aria-label={label}>
      <span className={color} style={{ width: `${pct}%` }} />
    </div>
  );
}

// A circular progress ring with content in the middle.
export function Ring({ value, max, size = 96, stroke = 10, color = "var(--color-green)", children, label }) {
  const r = (size - stroke) / 2, c = 2 * Math.PI * r;
  const pct = max > 0 ? Math.min(1, value / max) : 0;
  return (
    <div className="relative shrink-0" style={{ width: size, height: size }} role="img" aria-label={label}>
      <svg width={size} height={size} className="-rotate-90">
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="var(--color-locked)" strokeWidth={stroke} />
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke={color} strokeWidth={stroke} strokeLinecap="round"
          strokeDasharray={c} strokeDashoffset={c * (1 - pct)} style={{ transition: "stroke-dashoffset .6s ease" }} />
      </svg>
      <div className="absolute inset-0 grid place-items-center text-center">{children}</div>
    </div>
  );
}

// A number with its name, for profile and progress pages.
export function StatTile({ icon, iconClass, value, label }) {
  return (
    <div className="card flex items-center gap-3 p-4">
      <Icon name={icon} size={26} className={`shrink-0 ${iconClass}`} />
      <div className="min-w-0">
        <div className="text-xl leading-tight font-semibold tabular-nums">{value}</div>
        <div className="text-[15px] text-mute">{label}</div>
      </div>
    </div>
  );
}

// ---------- Helpers ----------

// Daily goals to choose from (Settings and the welcome).
export const GOALS = [
  { xp: 10, label: "Casual" },
  { xp: 20, label: "Regular" },
  { xp: 30, label: "Serious" },
  { xp: 50, label: "Intense" },
];

export const fmt = (n) => n.toLocaleString();

// The days of the current week (Monday first) from the summary's day list.
export function thisWeek(summary) {
  const byDate = Object.fromEntries(summary.days.map((d) => [d.date, d]));
  const t = new Date(summary.today + "T12:00:00Z");
  const back = (t.getUTCDay() + 6) % 7;
  return Array.from({ length: 7 }, (_, i) => {
    const d = new Date(t);
    d.setUTCDate(t.getUTCDate() - back + i);
    const date = d.toISOString().slice(0, 10);
    return { date, label: (lang === "my" ? "တအဗကသစန" : "MTWTFSS")[i], name: d.toLocaleDateString(locale, { weekday: "short", timeZone: "UTC" }),
      xp: byDate[date]?.xp ?? 0, frozen: !!byDate[date]?.frozen, future: date > summary.today, today: date === summary.today };
  });
}

const AVATAR = ["bg-green", "bg-blue", "bg-orange", "bg-red", "bg-yellow"];
export function Avatar({ name, size = 40, me = false }) {
  const initials = name.split(/\s+/).map((w) => w[0]).join("").slice(0, 2).toUpperCase() || "?";
  const color = AVATAR[[...name].reduce((a, ch) => a + ch.charCodeAt(0), 0) % AVATAR.length];
  return (
    <span className={`grid shrink-0 place-items-center rounded-full font-bold text-on-color ${color} ${me ? "ring-4 ring-blue-soft" : ""}`}
      style={{ width: size, height: size, fontSize: size * 0.38 }} aria-hidden="true">{initials}</span>
  );
}

export function unitProgress(unit, completed) {
  return unit.lessons.filter((l) => completed.has(l.id)).length;
}

// A medal with a bevelled edge and a shine. Locked ones are dark glass.
export function BadgeIcon({ badge, size = 64 }) {
  const c = UNIT[badge.color] || UNIT.green, uid = useId();
  const earned = !!badge.earnedAt;
  return (
    <span className="relative inline-grid place-items-center" style={{ width: size, height: size, filter: earned && size > 50 ? `drop-shadow(0 0 ${size / 6}px color-mix(in srgb, ${c.hex} 60%, transparent))` : undefined }}>
      <svg width={size} height={size} viewBox="0 0 64 64" aria-hidden="true">
        <defs>
          <linearGradient id={`${uid}a`} x1=".15" x2=".85" y2="1"><stop stopColor={earned ? `color-mix(in srgb, ${c.hex} 45%, #fff)` : "var(--color-locked-dark)"} stopOpacity={earned ? 1 : 0.7} /><stop offset="1" stopColor={earned ? c.dark : "var(--color-locked)"} /></linearGradient>
          <linearGradient id={`${uid}b`} x1=".2" x2=".8" y2="1"><stop stopColor={earned ? c.hex : "var(--color-locked)"} /><stop offset="1" stopColor={earned ? `color-mix(in srgb, ${c.dark} 86%, #0A1024)` : "var(--color-card)"} /></linearGradient>
        </defs>
        <path d="M32 3 57 17v30L32 61 7 47V17z" fill={`url(#${uid}a)`} stroke={`url(#${uid}a)`} strokeWidth="4" strokeLinejoin="round" />
        <path d="M32 9.5 51.5 20.5v23L32 54.5 12.5 43.5v-23z" fill={`url(#${uid}b)`} stroke={`url(#${uid}b)`} strokeWidth="2" strokeLinejoin="round" />
        <path d="M32 9.5 51.5 20.5v5Q32 20 12.5 33V20.5z" fill="#fff" opacity={earned ? 0.26 : 0.06} />
      </svg>
      <Icon name={earned ? badge.icon : "lock"} size={size * 0.4} className={`absolute ${earned ? "text-on-color" : "text-mute"}`} />
    </span>
  );
}
