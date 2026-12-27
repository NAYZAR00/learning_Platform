import { useEffect, useState } from "react";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { Logo } from "./brand.jsx";
import { Dialog, CloseButton } from "./kit.jsx";
import { AccountMenu, Notifications } from "./TopMenus.jsx";
import { Bar, Ring, fmt, thisWeek } from "./ui.jsx";
import { LangSwitch } from "../i18n/ui.jsx";
import { ThemePicker, ThemeSwitch } from "../theme.jsx";
import Search from "./Search.jsx";
import Help from "./Help.jsx";
import MissionsCard from "./Missions.jsx";

export const LEARN = [
  { to: "/", label: "Home", icon: "home" },
  { to: "/path", label: "Learning paths", short: "Paths", icon: "map" },
  { to: "/courses", label: "Courses", icon: "book", also: ["/course", "/roadmap", "/learn"] },
  { to: "/playground", label: "Python playground", icon: "terminal" },
  { to: "/practice", label: "Challenges", short: "Practice", icon: "code", also: ["/challenges"] },
  { to: "/projects", label: "Projects", icon: "cube" },
  { to: "/pip", label: "AI tutor", icon: "chat" },
  { to: "/community", label: "Community", icon: "people", also: ["/leaderboard"] },
  { to: "/achievements", label: "Achievements", icon: "trophy" },
];
export const YOU = [
  { to: "/account", label: "Account", icon: "lock" },
  { to: "/profile", label: "Profile", icon: "user" },
  { to: "/settings", label: "Settings", icon: "gear" },
];
const ADMIN = { to: "/admin", label: "Admin", icon: "chart" };
const isStaff = (account) => account?.role === "admin" || account?.role === "instructor";
const PROFILE = YOU.find((n) => n.to === "/profile");
// The four tabs on phones; everything else is under More.
const TABS = ["/", "/path", "/courses", "/practice"].map((to) => LEARN.find((n) => n.to === to));
const REST = [...LEARN, ...YOU].filter((n) => !TABS.includes(n));

const under = (path, to) => path === to || path.startsWith(to + "/");
const isActive = (path, n) => (n.to === "/" ? path === "/" : [n.to, ...(n.also || [])].some((to) => under(path, to)));

// The sidebar is wide on desktops and a strip of icons on tablets, until the
// learner chooses; the choice is kept in this browser.
const SIDE = "academy-sidebar";
function useSidebar() {
  const [wide, setWide] = useState(() => { try { const s = localStorage.getItem(SIDE); if (s) return s === "wide"; } catch { /* use the default */ } return matchMedia("(min-width: 1100px)").matches; });
  const toggle = () => setWide((w) => { try { localStorage.setItem(SIDE, w ? "rail" : "wide"); } catch { /* not remembered */ } return !w; });
  return [wide, toggle];
}

// The frame around every page. Computers and tablets: a sidebar and a top bar.
// Phones: a top bar, and tabs at the bottom.
// `panel` adds today's numbers beside the page on wide screens; `roomy` gives
// the page more width.
export default function Shell({ path, me, id, account, children, panel = false, roomy = false }) {
  const [open, setOpen] = useState(""); // "search", "help" or "more"
  const [wide, toggle] = useSidebar();
  const close = () => setOpen("");
  const width = roomy ? "max-w-[1440px]" : "max-w-[1180px]";
  useEffect(() => { setOpen(""); }, [path]);
  // "/" or Ctrl/Cmd+K opens search, except while typing.
  useEffect(() => {
    const onKey = (e) => {
      const typing = e.target.closest?.("input, textarea, select, [contenteditable=true], .monaco-editor");
      if (((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") || (e.key === "/" && !typing && !e.metaKey && !e.ctrlKey)) {
        if (document.querySelector("dialog[open]")) return;
        e.preventDefault();
        setOpen("search");
      }
    };
    addEventListener("keydown", onKey);
    return () => removeEventListener("keydown", onKey);
  }, []);

  return (
    <div className="academy">
      <a href="#main" className="sr-only z-50 rounded-lg bg-card px-4 py-2 font-medium focus:not-sr-only focus:fixed focus:top-3 focus:left-3">
        Skip to content
      </a>

      <aside className={`side fixed inset-y-0 left-0 z-40 hidden flex-col border-r px-3 py-4 md:flex ${wide ? "w-[240px] overflow-y-auto" : "is-rail w-[76px]"}`}>
        <div className={`mb-5 flex items-center ${wide ? "justify-between pl-1" : "flex-col gap-2"}`}>
          <Link to="/" aria-label="Python Academy home"><Logo compact={!wide} /></Link>
          <button type="button" className="icon-btn" onClick={toggle} aria-expanded={wide} aria-label={wide ? "Make the menu smaller" : "Make the menu wider"} title={wide ? "Make the menu smaller" : "Make the menu wider"}><Icon name="sidebar" size={20} /></button>
        </div>
        <nav aria-label="Main" className="flex flex-col gap-1">
          {LEARN.map((n) => <NavItem key={n.to} n={n} on={isActive(path, n)} wide={wide} />)}
          <NavItem n={PROFILE} on={isActive(path, PROFILE)} wide={wide} />
          {isStaff(account) && <NavItem n={ADMIN} on={isActive(path, ADMIN)} wide={wide} />}
        </nav>
        <div className={`mt-auto flex flex-col gap-2 pt-4 ${wide ? "" : "items-center"}`}>
          {wide && <LangSwitch className="self-start" />}
          <div className={`flex items-center gap-1 ${wide ? "" : "flex-col"}`}>
            <ThemeSwitch />
            <Link to="/settings" className="icon-btn" aria-label="Settings" title="Settings" aria-current={path === "/settings" ? "page" : undefined}><Icon name="gear" size={20} /></Link>
            <button type="button" className="icon-btn" onClick={() => setOpen("help")} aria-label="Help" title="Help" aria-haspopup="dialog"><Icon name="help" size={20} /></button>
          </div>
        </div>
      </aside>

      <div className={`frame transition-[padding] ${wide ? "md:pl-[240px]" : "md:pl-[76px]"}`}>
        <header className="topbar sticky top-0 z-30 border-b bg-page/80 backdrop-blur-lg" style={{ borderColor: "var(--edge)" }}>
          <div className={`mx-auto flex h-16 items-center gap-1 px-3 sm:px-6 lg:gap-2 ${width}`}>
            <Link to="/" aria-label="Python Academy home" className="mr-1 md:hidden"><Logo compact /></Link>
            <button type="button" onClick={() => setOpen("search")} aria-haspopup="dialog"
              className="hidden h-11 w-full max-w-[420px] items-center gap-2.5 rounded-xl border bg-card/70 px-3.5 text-left text-mute transition-colors hover:border-primary md:flex" style={{ borderColor: "var(--edge)" }}>
              <Icon name="search" size={20} /><span className="flex-1 truncate">Search lessons and challenges</span>
              <kbd className="rounded-md border border-line px-1.5 font-sans text-sm" translate="no">/</kbd>
            </button>
            <div className="ml-auto flex items-center gap-0.5 sm:gap-1.5">
              {me && <StatChips me={me} />}
              <button type="button" className="icon-btn max-sm:w-9 md:hidden" onClick={() => setOpen("search")} aria-label="Search" aria-haspopup="dialog"><Icon name="search" size={22} /></button>
              {me && <Notifications id={id} me={me} path={path} />}
              {me && <AccountMenu me={me} account={account} path={path} onHelp={() => setOpen("help")} />}
            </div>
          </div>
        </header>

        <div className={`mx-auto flex gap-8 px-4 pt-6 pb-28 sm:px-6 md:pb-16 ${width}`}>
          <main id="main" className="min-w-0 flex-1" tabIndex={-1} style={{ outline: "none" }}>
            <div key={path} className="page-in">{children}</div>
          </main>
          {panel && me && (
            <aside className="hidden w-[300px] shrink-0 xl:block" aria-label="Your day">
              <div className="sticky top-24 flex flex-col gap-4"><TodayPanel me={me} /></div>
            </aside>
          )}
        </div>
      </div>

      <BottomNav path={path} onMore={() => setOpen("more")} />
      {open === "search" && <Search id={id} onClose={close} />}
      {open === "help" && <Help onClose={close} />}
      {open === "more" && <More path={path} staff={isStaff(account)} onClose={close} />}
    </div>
  );
}

function NavItem({ n, on, wide }) {
  return (
    <Link to={n.to} aria-current={on ? "page" : undefined} className="nav-item">
      <Icon name={n.icon} size={21} /><span className={wide ? "" : "nav-tip"}>{n.label}</span>
    </Link>
  );
}

// Phones: the main pages, always in reach of the thumb.
function BottomNav({ path, onMore }) {
  const tab = (on) => `flex min-h-16 flex-col items-center justify-center gap-1 text-xs ${on ? "font-semibold text-blue-ink" : "text-mute"}`;
  const pill = (on) => `grid h-7 w-14 place-items-center rounded-full ${on ? "bg-blue-soft" : ""}`;
  const rest = REST.some((n) => isActive(path, n));
  return (
    <nav aria-label="Main" className="fixed inset-x-0 bottom-0 z-30 grid grid-cols-5 border-t border-line bg-card pb-[env(safe-area-inset-bottom)] md:hidden">
      {TABS.map((n) => {
        const on = isActive(path, n);
        return (
          <Link key={n.to} to={n.to} aria-current={on ? "page" : undefined} aria-label={n.label} className={tab(on)}>
            <span className={pill(on)}><Icon name={n.icon} size={22} /></span><span>{n.short || n.label}</span>
          </Link>
        );
      })}
      <button type="button" className={tab(rest)} onClick={onMore} aria-haspopup="dialog">
        <span className={pill(rest)}><Icon name="more" size={22} strokeWidth={3} /></span><span>More</span>
      </button>
    </nav>
  );
}

function More({ path, staff, onClose }) {
  return (
    <Dialog onClose={onClose} labelledby="more-nav-h">
      <div className="flex items-center justify-between px-5 pt-3">
        <h2 id="more-nav-h" className="text-xl">More</h2><CloseButton onClick={onClose} />
      </div>
      <nav aria-label="More pages" className="flex flex-col gap-1 p-3">
        {[...REST, ...(staff ? [ADMIN] : [])].map((n) => (
          <Link key={n.to} to={n.to} onClick={onClose} aria-current={isActive(path, n) ? "page" : undefined}
            className={`flex min-h-12 items-center gap-3 rounded-xl px-3 text-[17px] ${isActive(path, n) ? "bg-blue-soft text-blue-ink" : "hover:bg-page"}`}>
            <Icon name={n.icon} size={22} className="text-mute" />{n.label}
          </Link>
        ))}
      </nav>
      <div className="flex flex-col items-start gap-3 border-t border-line p-5"><LangSwitch /><ThemePicker /></div>
    </Dialog>
  );
}

export function StatChips({ me }) {
  const s = me.streak, from = me.xp - me.levelStart, need = me.levelNext - me.levelStart;
  return (
    <div className="flex items-center">
      <span className="chip max-sm:px-1.5" title={`${s.current}-day streak`}>
        <Icon name="flame" size={20} className={s.activeToday ? "text-orange" : "text-locked-dark"} />
        <span className="tabular-nums">{s.current}</span><span className="sr-only">day streak</span>
      </span>
      <span className="chip max-sm:px-1.5" title={`${me.xp} XP`}>
        <Icon name="bolt" size={20} className="text-yellow" />
        <span className="tabular-nums">{fmt(me.xp)}</span><span className="sr-only">XP</span>
      </span>
      <Link to="/achievements" className="hidden min-h-11 items-center gap-2.5 rounded-xl px-2 hover:bg-locked lg:flex" title={`${fmt(me.levelNext - me.xp)} XP to level ${me.level + 1}`}>
        <span className="text-sm font-medium whitespace-nowrap">Level {me.level}</span>
        <Bar value={from} max={need} color="bg-primary" className="!w-20" label="Progress to the next level" />
      </Link>
    </div>
  );
}

// ---------- Today: used beside the path and course, and on the home page ----------

export function StreakCard({ me }) {
  const s = me.streak;
  return (
    <section className="card" aria-labelledby="streak-h">
      <h2 id="streak-h" className="card-title flex items-center gap-2">
        <Icon name="flame" size={24} className={s.activeToday ? "text-orange" : "text-locked-dark"} />{s.current}-day streak
      </h2>
      <ol className="mt-4 grid grid-cols-7 gap-1 text-center" aria-label="This week">
        {thisWeek(me).map((d) => (
          <li key={d.date} className="flex flex-col items-center gap-1.5">
            <span className={`grid size-7 place-items-center rounded-full ${d.xp > 0 ? "bg-orange text-on-color" : d.frozen ? "bg-blue-soft text-blue-ink" : "bg-locked"} ${d.today ? "ring-2 ring-orange ring-offset-2 ring-offset-card" : ""}`}
              title={`${d.name}: ${d.xp} XP${d.frozen ? " (streak freeze)" : ""}`}>
              {d.xp > 0 ? <Icon name="check" size={15} strokeWidth={3} /> : d.frozen ? <Icon name="snow" size={13} /> : null}
            </span>
            <span className={`text-xs ${d.today ? "font-semibold" : "text-mute"}`}>{d.label}</span>
          </li>
        ))}
      </ol>
      <p className="mt-4 text-[15px] text-mute">
        {s.activeToday ? "You practised today. See you tomorrow!" : s.current > 0 ? "Finish a lesson today to keep your streak." : "Finish a lesson to start a streak."}
        {" "}{s.freezes > 0 && <>You have {s.freezes} streak freeze{s.freezes > 1 ? "s" : ""}.</>}
      </p>
    </section>
  );
}

export function GoalCard({ me }) {
  const goal = me.dailyGoal, left = goal.target - goal.today;
  return (
    <section className="card flex items-center gap-4" aria-labelledby="goal-h">
      <Ring value={goal.today} max={goal.target} size={72} stroke={8} color="var(--color-yellow)" label={`${goal.today} of ${goal.target} XP today`}>
        <Icon name={left <= 0 ? "check" : "bolt"} size={26} className="text-yellow" />
      </Ring>
      <div className="min-w-0">
        <h2 id="goal-h" className="card-title">Daily goal</h2>
        <p><span className="tabular-nums">{goal.today}</span> / {goal.target} XP</p>
        <Link to="/settings" className="link text-[15px]">Change goal</Link>
      </div>
    </section>
  );
}

// Links between the pages of one section, such as the two courses.
export function PageTabs({ items, path, label }) {
  return (
    <nav className="page-tabs" aria-label={label}>
      {items.map(([to, text]) => <Link key={to} to={to} aria-current={path === to ? "page" : undefined}>{text}</Link>)}
    </nav>
  );
}

function TodayPanel({ me }) {
  return <><StreakCard me={me} /><GoalCard me={me} /><MissionsCard me={me} /></>;
}
