// Python Academy's own brand: a rounded "{ }" mark and Pip, a friendly
// robot who cheers learners on.

export function Logo({ compact = false }) {
  return (
    <span className="inline-flex items-center gap-2.5">
      <svg width="36" height="36" viewBox="0 0 40 40" aria-hidden="true">
        <rect width="40" height="40" rx="12" fill="var(--color-primary)" />
        <path d="M15 11c-3 0-4 1.6-4 4v2.2c0 1.6-.8 2.4-2.4 2.8 1.6.4 2.4 1.2 2.4 2.8V25c0 2.4 1 4 4 4M25 11c3 0 4 1.6 4 4v2.2c0 1.6.8 2.4 2.4 2.8-1.6.4-2.4 1.2-2.4 2.8V25c0 2.4-1 4-4 4"
          fill="none" stroke="var(--color-on-primary)" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
        <circle cx="20" cy="20" r="2.6" fill="var(--color-on-primary)" />
      </svg>
      {!compact && (
        <span className="text-lg leading-none font-semibold text-ink" style={{ fontFamily: "var(--font-display)" }} translate="no">
          Python Academy
        </span>
      )}
    </span>
  );
}

// Pip the robot, drawn flat. The 3D one is in station/scene/Robot.tsx.
// `mood` changes the face: happy, wow or sleepy.
export function Mascot({ size = 120, mood = "happy", className = "" }) {
  const glow = "#00E5FF";
  return (
    <svg width={size} height={size} viewBox="0 0 120 120" className={className} role="img" aria-label="Pip, the Python Academy robot">
      <ellipse cx="60" cy="113" rx="26" ry="4" fill="#00BFFF" opacity=".28" />
      <path d="M60 20V11" stroke="#51658F" strokeWidth="3.5" strokeLinecap="round" />
      <circle cx="60" cy="9" r="4.5" fill={glow} />
      <rect x="16" y="35" width="12" height="22" rx="6" fill="#51658F" /><rect x="92" y="35" width="12" height="22" rx="6" fill="#51658F" />
      <rect x="23" y="19" width="74" height="54" rx="21" fill="#DCE7F7" stroke="#8EA3C7" strokeWidth="1.5" />
      <rect x="31" y="27" width="58" height="37" rx="14" fill="#0A1733" />
      {mood === "sleepy"
        ? <path d="M42 45q5 4 10 0M68 45q5 4 10 0" fill="none" stroke={glow} strokeWidth="3.5" strokeLinecap="round" />
        : <><rect x="43" y="36" width="8" height={mood === "wow" ? 15 : 12} rx="4" fill={glow} /><rect x="69" y="36" width="8" height={mood === "wow" ? 15 : 12} rx="4" fill={glow} /></>}
      {mood === "wow"
        ? <circle cx="60" cy="54" r="3.6" fill="none" stroke={glow} strokeWidth="2.6" />
        : <path d="M53 52q7 6 14 0" fill="none" stroke={glow} strokeWidth="3" strokeLinecap="round" />}
      <path d="M39 80h42c0 16-8 26-21 26S39 96 39 80z" fill="#DCE7F7" stroke="#8EA3C7" strokeWidth="1.5" strokeLinejoin="round" />
      <path d="M56 85c-3 0-2 5-5 6 3 1 2 6 5 6M64 85c3 0 2 5 5 6-3 1-2 6-5 6" fill="none" stroke="#0A8FD0" strokeWidth="2.6" strokeLinecap="round" />
      <rect x="22" y="80" width="11" height="19" rx="5.5" fill="#DCE7F7" stroke="#8EA3C7" strokeWidth="1.5" /><rect x="87" y="80" width="11" height="19" rx="5.5" fill="#DCE7F7" stroke="#8EA3C7" strokeWidth="1.5" />
    </svg>
  );
}
