import { useCallback, useEffect, useRef, useState } from "react";
import { api, becomeGuest } from "../api.js";
import { Link } from "../router.jsx";
import { lang } from "../i18n/index.js";
import { Icon } from "./icons.jsx";
import { toast } from "./kit.jsx";
import { Avatar, Ring } from "./ui.jsx";

// The two menus at the right of the top bar: what's new, and who you are.

// A button with a panel below it. It closes on Escape, on a click elsewhere,
// when the focus leaves it, and when the page changes.
function Menu({ label, trigger, path, onOpen, children }) {
  const [open, setOpen] = useState(false);
  const box = useRef(null), button = useRef(null);
  useEffect(() => { setOpen(false); }, [path]);
  useEffect(() => {
    if (!open) return;
    const away = (e) => { if (!box.current?.contains(e.target)) setOpen(false); };
    const key = (e) => { if (e.key === "Escape") { setOpen(false); button.current?.focus(); } };
    addEventListener("pointerdown", away); addEventListener("focusin", away); addEventListener("keydown", key);
    return () => { removeEventListener("pointerdown", away); removeEventListener("focusin", away); removeEventListener("keydown", key); };
  }, [open]);
  return (
    <div ref={box} className="relative">
      <button ref={button} type="button" className="icon-btn relative max-sm:w-9" aria-label={label} title={label} aria-expanded={open}
        onClick={() => { if (!open) onOpen?.(); setOpen(!open); }}>{trigger}</button>
      {open && <div className="menu" role="region" aria-label={label}>{children(() => setOpen(false))}</div>}
    </div>
  );
}

const TONE = { badge: "text-yellow", mission: "text-green", level: "text-primary", stage: "text-cyan", streak: "text-orange", chest: "text-yellow", review: "text-cyan", news: "text-primary" };

function when(at) {
  const min = Math.round((Date.now() - new Date(at)) / 60000);
  const f = new Intl.RelativeTimeFormat(lang === "my" ? "my-u-nu-latn" : "en", { numeric: "auto" });
  return min < 60 ? f.format(-Math.max(min, 0), "minute") : min < 1440 ? f.format(-Math.round(min / 60), "hour") : f.format(-Math.round(min / 1440), "day");
}

export function Notifications({ id, me, path }) {
  const [items, setItems] = useState(null);
  const load = useCallback(() => api.notifications(id).then((r) => setItems(r.items), () => setItems((x) => x)), [id]);
  // New ones can only come from something the learner did, which changes their XP.
  useEffect(() => { load(); }, [load, me.xp, me.today]);
  const unread = items?.filter((n) => n.unread).length || 0;
  // Opening the list counts as reading it. The marks stay until it is opened again.
  const read = () => { if (unread) api.readNotifications(id).then(() => setItems((l) => l.map((n) => ({ ...n, fresh: n.unread, unread: false })))).catch(() => {}); else setItems((l) => l && l.map((n) => ({ ...n, fresh: false }))); };
  return (
    <Menu path={path} onOpen={read} label={unread ? `Notifications, ${unread} new` : "Notifications"} trigger={<>
      <Icon name="bell" size={22} />
      {unread > 0 && <span className="absolute top-1 right-0.5 grid h-[18px] min-w-[18px] animate-pop place-items-center rounded-full bg-primary px-1 text-xs font-semibold text-on-primary" aria-hidden="true">{unread}</span>}
    </>}>
      {(close) => (
        <>
          <h2 className="px-5 pt-4 pb-2 text-lg">Notifications</h2>
          {!items ? <p className="px-5 pb-5 text-mute">They didn't load. <button type="button" className="link" onClick={load}>Try again</button></p>
            : items.length === 0 ? <p className="px-5 pb-5 text-mute">Nothing yet. Badges, finished missions and newly opened worlds will show up here.</p>
            : <ul className="max-h-[min(60vh,460px)] overflow-y-auto px-2 pb-2">
                {items.map((n) => (
                  <li key={n.id}>
                    <Row to={n.to} onClick={close}>
                      <Icon name={n.icon} size={22} className={`mt-0.5 shrink-0 ${TONE[n.kind]}`} />
                      <span className="min-w-0 flex-1">
                        <span className="block leading-snug font-medium" translate={n.kind === "news" ? "no" : undefined}>{n.title}</span>
                        <span className="block text-sm whitespace-pre-wrap text-mute" translate={n.kind === "news" ? "no" : undefined}>{n.text}</span>
                        <span className="block text-sm text-mute" translate="no">{when(n.at)}</span>
                      </span>
                      {(n.unread || n.fresh) && <span className="mt-2 size-2 shrink-0 rounded-full bg-primary" role="img" aria-label="New" />}
                    </Row>
                  </li>
                ))}
              </ul>}
        </>
      )}
    </Menu>
  );
}

// Announcements lead nowhere, so they aren't links.
const Row = ({ to, onClick, children }) => (to ? <Link to={to} className="menu-row !items-start !py-3" onClick={onClick}>{children}</Link> : <div className="flex items-start gap-3 px-3.5 py-3">{children}</div>);

export async function signOut() {
  try { await api.signOut(); } catch (e) { toast(`Not signed out: ${e.message}`, "red"); return; }
  becomeGuest();
  location.assign("/");
}

export function AccountMenu({ me, account, path, onHelp }) {
  return (
    <Menu path={path} label="Your account" trigger={
      <Ring value={me.xp - me.levelStart} max={me.levelNext - me.levelStart} size={42} stroke={3} color="var(--color-primary)" label={`Level ${me.level}`}><Avatar name={me.name} size={32} /></Ring>
    }>
      {(close) => (
        <>
          <div className="border-b px-5 py-4" style={{ borderColor: "var(--edge)" }}>
            <p className="truncate font-semibold">{me.name}</p>
            <p className="text-[15px] text-mute">{account ? <>Signed in as <span translate="no">{account.username}</span></> : "Guest. Your progress is only in this browser."}</p>
          </div>
          <div className="p-2">
            {!account && <Link to="/account" className="menu-row font-semibold text-blue-ink" onClick={close}><Icon name="lock" size={20} />Sign in or create an account</Link>}
            <Link to="/profile" className="menu-row" onClick={close}><Icon name="user" size={20} className="text-mute" />Profile</Link>
            <Link to="/settings" className="menu-row" onClick={close}><Icon name="gear" size={20} className="text-mute" />Settings</Link>
            {account && <Link to="/account" className="menu-row" onClick={close}><Icon name="lock" size={20} className="text-mute" />Account</Link>}
            <button type="button" className="menu-row" onClick={() => { close(); onHelp(); }}><Icon name="help" size={20} className="text-mute" />Help</button>
            {account && <button type="button" className="menu-row" onClick={signOut}><Icon name="logout" size={20} className="text-mute" />Sign out</button>}
          </div>
        </>
      )}
    </Menu>
  );
}
