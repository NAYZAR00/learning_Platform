import { Suspense, lazy, useEffect, useRef, useState, type CSSProperties, type MouseEvent, type PointerEvent } from "react";
import Boundary from "../Boundary.jsx";
import { Link } from "../router.jsx";
import { Icon } from "../academy/icons.jsx";
import IslandArt from "./IslandArt";
import { hasWebGL, useQuality } from "./useQuality";
import { TALL, WIDE, world, type ProjectList, type Spot } from "./world";
import type { Me, UnitCourse } from "./types";

const World = lazy(() => import("./scene/World"));

const LEGEND = [["done", "Finished"], ["here", "You're here"], ["open", "Open"], ["locked", "Locked"]] as const;

function useNarrow() {
  const q = "(max-width: 767px)", [narrow, set] = useState(() => matchMedia(q).matches);
  useEffect(() => { const m = matchMedia(q), f = () => set(m.matches); m.addEventListener("change", f); return () => m.removeEventListener("change", f); }, []);
  return narrow;
}

// The curriculum as floating islands. The islands are drawn in 3D; every one
// has an ordinary link on top, so the map works with a keyboard, a screen
// reader and touch, and also when 3D isn't available.
// With onSelect, choosing an island opens it on the same page, and the map can
// be zoomed and dragged.
export default function LearningWorld({ course, me, projects, selected, onSelect }: { course: UnitCourse; me: Me; projects: ProjectList | null; selected?: string; onSelect?: (id: string) => void }) {
  const layout = useNarrow() ? TALL : WIDE;
  const { quality, still } = useQuality();
  const { spots, ways } = world(course, me, projects, layout);
  const [active, setActive] = useState("");
  const chosen = spots.find((s) => s.id === selected);
  const pan = usePan(chosen && [chosen.x / layout.width + 0.5, 0.5 - chosen.y / layout.height]);
  const flat = <>{spots.map((s) => <span key={s.id} className="isle-flat" style={place(s, layout)}><IslandArt id={s.id} icon={s.icon} locked={s.state === "locked"} className="h-full w-full rounded-full" /></span>)}</>;
  const done = spots.filter((s) => s.state === "done").length;
  return (
    <section id="world" className="night world" aria-labelledby="world-h">
      <header className="world-head">
        <h2 id="world-h" className="text-xl sm:text-2xl">Learning World</h2>
        <p className="mt-1 text-[15px] text-mute">{done === spots.length ? "Every world is finished. You've mastered it all." : "Finish an island to open the ones it leads to."}</p>
      </header>
      {onSelect && <ZoomButtons pan={pan} />}
      <div className={`world-view ${pan.zoom > 1 ? "is-zoomed" : ""}`} style={{ "--w": layout.width, "--h": layout.height, "--zoom": pan.zoom } as CSSProperties} {...pan.view}>
      <div className="world-map">
        {hasWebGL ? <Boundary fallback={flat}><Suspense fallback={<div className="world-wait" role="status"><span className="sr-only">Loading the map…</span></div>}><World spots={spots} ways={ways} width={layout.width} height={layout.height} active={active || selected || ""} quality={quality} still={still} /></Suspense></Boundary> : flat}
        <ol>
          {spots.map((s) => (
            <li key={s.id} className={`isle is-${s.state} ${s.x > layout.width * 0.12 ? "is-right" : ""}`} style={place(s, layout)}>
              <Link to={onSelect ? `/path#${s.id}` : s.to} className={`isle-link ${selected === s.id ? "is-chosen" : ""}`} aria-current={selected === s.id ? "true" : s.state === "here" ? "step" : undefined} draggable={false}
                onClick={onSelect && ((e: MouseEvent) => { if (e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); onSelect(s.id); })}
                onPointerEnter={() => setActive(s.id)} onPointerLeave={() => setActive("")} onFocus={() => setActive(s.id)} onBlur={() => setActive("")}>
                <span className="isle-label">
                  <span className="isle-name">{s.state === "locked" && <Icon name="lock" size={14} />}{s.state === "done" && <Icon name="check" size={15} strokeWidth={3} />}<span>{s.title}</span></span>
                  <Status s={s} />
                </span>
              </Link>
              <div className="isle-info" aria-hidden="true">
                <p>{s.text}</p>
                <p className="mt-2 text-mute">{s.what === "projects" ? <>{s.total} projects</> : <>{s.units} units, {s.total} steps</>}</p>
                {s.state === "locked" && <p className="mt-1 text-yellow-ink"><span>Finish first:</span> {s.needs.map((n, i) => <span key={n}>{i > 0 && ", "}<span>{n}</span></span>)}</p>}
                <p className="mt-2 font-semibold text-cyan-ink">{s.what === "projects" ? "Open the projects" : "Open the curriculum"}</p>
              </div>
            </li>
          ))}
        </ol>
      </div>
      </div>
      <ul className="world-key" aria-label="What the colours mean">{LEGEND.map(([k, label]) => <li key={k} className={`is-${k}`}><i />{label}</li>)}</ul>
    </section>
  );
}

const ZOOMS = [1, 1.4, 1.9];

// Zooming makes the map larger than its frame, which then scrolls: a finger or
// a trackpad moves it as usual, and a mouse can drag it.
function usePan(focus?: [number, number]) {
  const [zoom, setZoom] = useState(1);
  const box = useRef<HTMLDivElement>(null), drag = useRef<{ x: number; y: number; left: number; top: number; moved: boolean } | null>(null);
  const to = (step: number) => {
    const el = box.current, next = ZOOMS[Math.min(Math.max(step, 0), ZOOMS.length - 1)];
    if (!el || next === zoom) return;
    // The first step goes to the chosen island. After that, what is in the
    // middle of the frame stays there.
    const k = next / zoom;
    const [x, y] = zoom === 1 && focus ? [focus[0] * el.clientWidth * next, focus[1] * el.clientHeight * next] : [(el.scrollLeft + el.clientWidth / 2) * k, (el.scrollTop + el.clientHeight / 2) * k];
    setZoom(next);
    requestAnimationFrame(() => el.scrollTo(x - el.clientWidth / 2, y - el.clientHeight / 2));
  };
  const view = {
    ref: box,
    onPointerDown: (e: PointerEvent) => {
      const el = box.current!;
      drag.current = zoom > 1 && e.pointerType === "mouse" && e.button === 0 ? { x: e.clientX, y: e.clientY, left: el.scrollLeft, top: el.scrollTop, moved: false } : null;
    },
    onPointerMove: (e: PointerEvent) => {
      const d = drag.current;
      if (!d || !(e.buttons & 1)) return;
      if (!d.moved && Math.hypot(e.clientX - d.x, e.clientY - d.y) < 5) return;
      d.moved = true;
      box.current!.scrollTo(d.left - (e.clientX - d.x), d.top - (e.clientY - d.y));
    },
    // Letting go after a drag must not open the island under the pointer.
    onClickCapture: (e: MouseEvent) => { if (drag.current?.moved) { e.preventDefault(); e.stopPropagation(); } drag.current = null; },
  };
  return { zoom, step: ZOOMS.indexOf(zoom), to, view };
}

function ZoomButtons({ pan }: { pan: ReturnType<typeof usePan> }) {
  return (
    <div className="world-zoom" role="group" aria-label="Zoom the map">
      <button type="button" onClick={() => pan.to(pan.step + 1)} disabled={pan.step === ZOOMS.length - 1} aria-label="Zoom in" title="Zoom in"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 4v12M4 10h12" /></svg></button>
      <button type="button" onClick={() => pan.to(pan.step - 1)} disabled={pan.step === 0} aria-label="Zoom out" title="Zoom out"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h12" /></svg></button>
      {pan.step > 0 && <button type="button" className="px-3" onClick={() => pan.to(0)}>Show all</button>}
      <span className="sr-only" role="status">{pan.step > 0 && `Zoomed to ${Math.round(pan.zoom * 100)}%`}</span>
    </div>
  );
}

const place = (s: Spot, l: typeof WIDE): CSSProperties => ({ left: `${(s.x / l.width + 0.5) * 100}%`, top: `${(0.5 - s.y / l.height) * 100}%`, "--s": s.size } as CSSProperties);

function Status({ s }: { s: Spot }) {
  const pct = s.total ? Math.floor((s.done / s.total) * 100) : 0;
  if (s.state === "locked") return <span className="isle-note">Locked</span>;
  if (s.state === "done") return <span className="isle-note">Finished</span>;
  return (
    <>
      <span className="isle-note">{s.state === "here" && <><span>You're here</span>, </>}{s.what === "projects" ? <span><span className="tabular-nums">{s.done}</span> of {s.total} built</span> : <span className="tabular-nums">{pct}%</span>}</span>
      <span className="isle-bar"><span style={{ width: `${pct}%` }} /></span>
    </>
  );
}
