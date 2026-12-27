import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { Mascot } from "./brand.jsx";

// The parts every page shares: headers, dialogs, short messages, and what to
// show while something loads, fails or is empty. DESIGN.md has the rules.

// ---------- Loading data ----------

// [data, error, reload]. Loads again when deps change; reload() is for "Try again".
export function useLoad(load, deps) {
  const [state, setState] = useState({ data: null, error: null });
  const [n, setN] = useState(0);
  useEffect(() => {
    let live = true;
    setState({ data: null, error: null });
    load().then((data) => live && setState({ data, error: null }), (error) => live && setState({ data: null, error }));
    return () => { live = false; };
  }, [...deps, n]);
  return [state.data, state.error, () => setN((x) => x + 1)];
}

// Grey shapes in place of the page. `children` is read out by screen readers.
export function Skeleton({ shape = "page", children = "Loading…" }) {
  const box = (cls, key) => <div key={key} className={`skeleton ${cls}`} />;
  const many = (count, cls) => Array.from({ length: count }, (_, i) => box(cls, i));
  return (
    <div role="status">
      <span className="sr-only">{children}</span>
      <div aria-hidden="true">
        {shape === "list" ? <div className="flex flex-col gap-3">{many(6, "h-14")}</div>
          : shape === "lines" ? <div className="flex flex-col gap-2">{many(3, "h-4 last:w-2/3")}</div>
          : <>
              {box("h-9 w-64 max-w-full")}{box("mt-3 h-5 w-96 max-w-full")}{box("mt-8 h-44")}
              <div className="mt-6 grid gap-4 sm:grid-cols-2">{many(4, "h-28")}</div>
            </>}
      </div>
    </div>
  );
}

// ---------- Nothing here, or something wrong ----------

export function EmptyState({ mood = "happy", title, children, action, as: H = "h2" }) {
  return (
    <div className="flex flex-col items-center gap-3 px-4 py-8 text-center">
      <Mascot size={96} mood={mood} />
      <H className="text-xl">{title}</H>
      {children && <p className="max-w-md text-mute">{children}</p>}
      {action && <div className="mt-2 flex flex-wrap justify-center gap-2">{action}</div>}
    </div>
  );
}

/** @param {{ title?: string, error?: string, onRetry?: () => void, back?: [string, string] }} props */
export function ErrorState({ title = "This didn't load", error, onRetry, back }) {
  return (
    <div className="card" role="alert">
      <EmptyState mood="sleepy" title={title} action={<>
        {onRetry && <button type="button" className="btn btn-primary" onClick={onRetry}>Try again</button>}
        {back && <Link to={back[0]} className="btn btn-white">{back[1]}</Link>}
      </>}>
        {error === "Failed to fetch" ? "The site can't reach its server. Check your connection and try again." : error}
      </EmptyState>
    </div>
  );
}

// A line of help or warning inside a page. tone: blue, orange, red or green.
const TONE = {
  blue: "bg-blue-soft text-blue-ink", orange: "bg-orange-soft text-orange-ink",
  red: "bg-red-soft text-red-ink", green: "bg-green-soft text-green-ink",
};
export function Notice({ tone = "blue", icon = tone === "blue" ? "help" : "alert", className = "", children, ...rest }) {
  return (
    <div className={`flex items-start gap-2.5 rounded-xl px-4 py-3 ${TONE[tone]} ${className}`} {...rest}>
      <Icon name={icon} size={20} className="mt-0.5 shrink-0" /><div className="min-w-0">{children}</div>
    </div>
  );
}

// ---------- Page header ----------

// items: [[to, label], …, [null, label of this page]]
export function Crumbs({ items, className = "mb-4" }) {
  return (
    <nav aria-label="Breadcrumb" className={className}>
      <ol className="flex flex-wrap items-center gap-x-1.5 gap-y-1 text-[15px]">
        {items.map(([to, label], i) => (
          <li key={i} className="flex min-w-0 items-center gap-1.5">
            {i > 0 && <Icon name="chevron" size={14} className="shrink-0 text-mute" />}
            {to ? <Link to={to} className="link">{label}</Link> : <span className="text-mute" aria-current="page">{label}</span>}
          </li>
        ))}
      </ol>
    </nav>
  );
}

/** @param {{ title: any, children?: any, action?: any, crumbs?: any[] }} props */
export function PageHeader({ title, children, action, crumbs }) {
  return (
    <header className="mb-8">
      {crumbs && <Crumbs items={crumbs} />}
      <div className="flex flex-col items-start gap-x-6 gap-y-4 sm:flex-row sm:items-end sm:justify-between">
        <div className="min-w-0">
          <h1 className="text-[26px] leading-tight sm:text-3xl">{title}</h1>
          {children && <p className="mt-2 max-w-[62ch] text-[17px] text-mute">{children}</p>}
        </div>
        {action && <div className="shrink-0">{action}</div>}
      </div>
    </header>
  );
}

// ---------- Dialogs ----------

// The browser's own <dialog>: it keeps the focus inside, closes on Escape and
// gives the focus back afterwards. side: "center", "top" (search) or "right" (chat).
export function Dialog({ onClose, labelledby, label, side = "center", className = "", children }) {
  const ref = useRef(null);
  useLayoutEffect(() => {
    const el = ref.current, before = document.activeElement;
    el.showModal();
    el.querySelector("[data-focus]")?.focus();
    return () => { el.close(); before?.focus?.(); };
  }, []);
  return (
    <dialog ref={ref} className={`sheet is-${side} ${className}`} aria-labelledby={labelledby} aria-label={label}
      onCancel={(e) => { e.preventDefault(); onClose(); }}
      onPointerDown={(e) => { if (e.target === ref.current) onClose(); }}>
      <div className="sheet-body">{children}</div>
    </dialog>
  );
}

export function CloseButton({ onClick, label = "Close" }) {
  return <button type="button" className="icon-btn" onClick={onClick} aria-label={label}><Icon name="x" size={22} /></button>;
}

// Asks before something is lost. `stay` keeps things as they are and has the focus.
export function Confirm({ title, children, stay, go, onStay, onGo }) {
  return (
    <Dialog onClose={onStay} labelledby="confirm-h" className="max-w-md">
      <div className="p-6">
        <h2 id="confirm-h" className="text-xl">{title}</h2>
        <p className="mt-2 text-mute">{children}</p>
        <div className="mt-6 flex flex-col-reverse gap-2 sm:flex-row sm:justify-end">
          <button type="button" className="btn btn-danger" onClick={onGo}>{go}</button>
          <button type="button" className="btn btn-white" onClick={onStay} data-focus>{stay}</button>
        </div>
      </div>
    </Dialog>
  );
}

// ---------- Short messages ----------

const TOAST = "academy-toast";
// toast("Settings saved") or toast("Not saved: …", "red")
export const toast = (text, tone = "green") => dispatchEvent(new CustomEvent(TOAST, { detail: { text, tone } }));

export function Toaster() {
  const [now, setNow] = useState(null);
  useEffect(() => {
    let t;
    const show = (e) => { setNow(e.detail); clearTimeout(t); t = setTimeout(() => setNow(null), e.detail.tone === "red" ? 7000 : 3500); };
    addEventListener(TOAST, show);
    return () => { removeEventListener(TOAST, show); clearTimeout(t); };
  }, []);
  return (
    <div className="pointer-events-none fixed inset-x-0 bottom-24 z-50 flex justify-center px-4 md:bottom-8" role="status">
      {now && (
        <p key={now.text} className="flex animate-rise items-center gap-2.5 rounded-xl bg-ink px-4 py-3 text-page shadow-pop">
          <Icon name={now.tone === "red" ? "alert" : "check"} size={20} className="shrink-0" /><span>{now.text}</span>
        </p>
      )}
    </div>
  );
}

// How a page scrolls by itself: at once for people who ask for less motion.
export const glide = () => (matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth");
