import { useId } from "react";
import { Icon } from "../academy/icons.jsx";

const LAND: Record<string, [string, string]> = { // ground, light
  foundations: ["#3E9E86", "#42D99A"], advanced: ["#4A6FB5", "#7FA6FF"], math: ["#8E7BE8", "#C6A6FF"], data: ["#2F93B8", "#39D9FF"],
  ml: ["#C2659E", "#FF9AC4"], ai: ["#6A55DC", "#A98BFF"], projects: ["#C78A4B", "#FFC857"],
};

// An island drawn flat: thumbnails, and the Learning World without WebGL.
export default function IslandArt({ id, icon, tint, locked = false, className = "" }: { id: string; icon: string; tint?: string; locked?: boolean; className?: string }) {
  const uid = useId(), [ground, light] = locked ? ["#3A4468", "#7684A8"] : tint ? [`color-mix(in srgb, ${tint} 55%, #39406F)`, tint] : LAND[id] || LAND.foundations;
  return (
    <span className={`relative grid place-items-center overflow-hidden ${className}`} style={{ background: `radial-gradient(circle at 50% 42%, color-mix(in srgb, ${light} 38%, #131A35), #10162D 72%)` }} aria-hidden="true">
      <svg viewBox="0 0 120 90" className="h-full w-full" preserveAspectRatio="xMidYMid slice">
        <defs><linearGradient id={uid} x2="0" y2="1"><stop stopColor="#5E5096" /><stop offset="1" stopColor="#231D50" /></linearGradient></defs>
        {[[14, 16, 1], [100, 12, 1.2], [88, 30, .8], [24, 38, .8], [108, 56, 1], [10, 64, 1]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#fff" opacity=".6" />)}
        <path d="M26 53 94 53 84 64 74 68 66 80 59 86 52 76 42 70 34 62z" fill={`url(#${uid})`} />
        <path d="M60 53 74 68 66 80 59 86z" fill="#fff" opacity=".06" />
        <path d="M22 51q38-11 76 0l-4 5q-34 6-68 0z" fill={ground} />
        <path d="M22 51q38-11 76 0-38 9-76 0z" fill="#fff" opacity=".16" />
      </svg>
      <span className="absolute grid place-items-center" style={{ top: "22%", color: light, filter: `drop-shadow(0 0 10px ${light})` }}><Icon name={icon} size={30} strokeWidth={2.2} /></span>
    </span>
  );
}
