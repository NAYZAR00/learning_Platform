import { useEffect, useRef, useState } from "react";
import { frac } from "../progress.js";

// Transit-style map: one station per stage, filled as topics are ticked.
export default function RouteMap({ stages, done, isCore, hpw }) {
  const ref = useRef(null);
  const [W, setW] = useState(800);

  useEffect(() => {
    const ro = new ResizeObserver(([e]) => setW(e.contentRect.width || 800));
    ro.observe(ref.current);
    return () => ro.disconnect();
  }, []);

  const n = stages.length, vert = W < 620, pad = 70;
  const pts = stages.map((_, i) => vert ? [34, 44 + i * 84] : [pad + (i * (W - 2 * pad)) / (n - 1), i % 2 ? 165 : 85]);
  const H = vert ? n * 84 + 20 : 250;
  let d = `M${pts[0][0]} ${pts[0][1]}`;
  for (let i = 1; i < n; i++) {
    const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], mx = (x0 + x1) / 2;
    d += vert ? ` L${x1} ${y1}` : ` C${mx} ${y0} ${mx} ${y1} ${x1} ${y1}`;
  }
  const next = stages.findIndex((s) => isCore(s) && frac(s, done) < 1);
  const go = (id) => document.getElementById(id)?.scrollIntoView();
  const C = 2 * Math.PI * 7;

  return (
    <section className="band mapband" id="route"><div className="wrap">
      <div className="maphead"><h2>The route</h2><p>Tap a station to jump to it. Dashed stations are optional for your track.</p></div>
      <svg id="map" ref={ref} viewBox={`0 0 ${W} ${H}`} height={H} role="img" aria-label="Roadmap of learning stages">
        <path d={d} fill="none" stroke="var(--slate)" strokeWidth="8" strokeLinecap="round" />
        {stages.map((s, i) => {
          const [x, y] = pts[i], f = frac(s, done), core = isCore(s);
          const lx = vert ? x + 34 : x, ly = vert ? y - 4 : i % 2 ? y + 44 : y - 46, anc = vert ? "start" : "middle";
          return (
            <g key={s.id} className="st" tabIndex={0} role="link" aria-label={`${s.name}, ${Math.round(f * 100)}% done`}
              onClick={() => go(s.id)} onKeyDown={(e) => (e.key === "Enter" || e.key === " ") && (e.preventDefault(), go(s.id))}>
              <circle cx={x} cy={y} r="19" fill="var(--bg)" stroke={core ? "var(--acc)" : "var(--mut)"} strokeWidth="5" strokeDasharray={core ? undefined : "6 5"} />
              <circle cx={x} cy={y} r="7" fill="none" stroke="var(--acc)" strokeWidth="14" strokeDasharray={`${f * C} ${C}`} transform={`rotate(-90 ${x} ${y})`} />
              <text x={lx} y={ly} textAnchor={anc} fontSize="16" fontWeight="600">{s.name}</text>
              <text className="sub" x={lx} y={ly + 18} textAnchor={anc}>{s.short}, {Math.ceil(s.hours / hpw)} wk</text>
            </g>
          );
        })}
        {next >= 0 && (() => {
          const [x, y] = pts[next], tx = vert ? W - 8 : x, ty = vert ? y + 22 : next % 2 ? y - 44 : y + 46;
          return (
            <g>
              <rect x={vert ? tx - 96 : tx - 48} y={ty - 13} width="96" height="24" rx="12" fill="var(--acc)" />
              <text x={vert ? tx - 48 : tx} y={ty + 4} textAnchor="middle" fontSize="13" fontWeight="700" style={{ fill: "var(--on)" }}>You are here</text>
            </g>
          );
        })()}
      </svg>
    </div></section>
  );
}
