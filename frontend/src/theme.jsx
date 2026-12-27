import { useSyncExternalStore } from "react";
import { Icon } from "./academy/icons.jsx";

// Light and dark mode. The site follows the device until the learner
// chooses; the choice is kept in this browser. index.html applies a saved choice before the first paint, and
// academy.css turns <html data-theme> into colours.
const KEY = "academy-theme";
const device = window.matchMedia("(prefers-color-scheme: dark)");
const listeners = new Set();

function choice() {
  const t = document.documentElement.dataset.theme;
  return t === "light" || t === "dark" ? t : "system";
}

function show(t) {
  if (t === "light" || t === "dark") document.documentElement.dataset.theme = t;
  else delete document.documentElement.dataset.theme;
  listeners.forEach((f) => f());
}

function setTheme(t) {
  try {
    localStorage.setItem(KEY, t);
  } catch { /* storage is off: the choice lasts until the page is closed */ }
  show(t);
}

device.addEventListener("change", () => listeners.forEach((f) => f()));
// Keep other open tabs in step.
window.addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) show(e.newValue); });

const subscribe = (f) => { listeners.add(f); return () => listeners.delete(f); };
const useChoice = () => useSyncExternalStore(subscribe, choice);
export const useDark = () => useSyncExternalStore(subscribe, () => (choice() === "system" ? device.matches : choice() === "dark"));

// One button for headers: a moon in light mode, a sun in dark mode.
export function ThemeSwitch({ className = "" }) {
  const dark = useDark();
  const label = dark ? "Switch to light mode" : "Switch to dark mode";
  return (
    <button type="button" className={`icon-btn ${className}`} aria-label={label} title={label}
      onClick={() => setTheme(dark ? "light" : "dark")}>
      <Icon name={dark ? "sun" : "moon"} size={20} />
    </button>
  );
}

const OPTIONS = [
  { id: "light", label: "Light", icon: "sun" },
  { id: "dark", label: "Dark", icon: "moon" },
  { id: "system", label: "Same as device", icon: "gear" },
];

// All three choices, for the Settings page.
export function ThemePicker() {
  const now = useChoice();
  return (
    <div role="group" aria-label="Appearance" className="lang-switch theme-picker">
      {OPTIONS.map((o) => (
        <button key={o.id} type="button" aria-pressed={o.id === now} onClick={() => setTheme(o.id)}>
          <Icon name={o.icon} size={18} /> {o.label}
        </button>
      ))}
    </div>
  );
}
