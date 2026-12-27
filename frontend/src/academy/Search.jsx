import { useEffect, useMemo, useRef, useState } from "react";
import { api } from "../api.js";
import { navigate } from "../router.jsx";
import { tr } from "../i18n/index.js";
import { Icon } from "./icons.jsx";
import { CloseButton, Dialog } from "./kit.jsx";
import { LEARN, YOU } from "./Shell.jsx";

// Finds any lesson, challenge or page by its name, in English or Myanmar.

const PAGES = () => [...LEARN, ...YOU, { to: "/roadmap", label: "AI roadmap", icon: "compass" }, { to: "/practice/progress", label: "My coding progress", icon: "target" }, { to: "/challenges", label: "Classic challenges", icon: "trophy" }]
  .map((n) => ({ title: n.label, kind: "Page", to: n.to, icon: n.icon }));

// Everything there is to find. A part that fails to load is left out.
async function loadAll(id) {
  const [units, py, practice, me, roadmap, projects] = await Promise.allSettled([api.course(), api.pyCourse(id), api.practice(id), api.me(id), api.roadmap(), api.projects(id)]).then((r) => r.map((x) => x.value));
  if (!units && !py && !practice && !roadmap) throw new Error("offline");
  const items = PAGES();
  const done = new Set([...(me?.completed || []), ...(me?.open || [])]);
  units?.units.forEach((u) => u.lessons.forEach((l) => {
    const open = done.has(l.id);
    items.push({ title: l.title, kind: "Learning path", note: `Unit ${u.number}`, icon: "map", locked: !open, to: open ? `/lesson/${l.id}` : `/path#${u.id}` });
  }));
  py?.course.modules.forEach((m) => {
    items.push({ title: m.title, kind: "Python course", note: `Module ${m.number}`, icon: "book", locked: !py.modules[m.id]?.unlocked, to: `/course/m/${m.id}` });
    m.lessons.forEach((l) => {
      const open = py.lessons[l.id]?.unlocked;
      items.push({ title: l.title, kind: "Python course", note: `Lesson ${m.number}.${l.number}`, icon: "book", locked: !open, to: open ? `/course/lesson/${l.id}` : `/course/m/${m.id}` });
    });
  });
  practice?.challenges.forEach((c) => items.push({ title: c.title, kind: "Practice Missions", note: practice.categories.find((k) => k.id === c.category)?.title, icon: "code", to: `/practice/c/${c.id}` }));
  // Subjects such as "Gradient Descent" lead to the unit or module that teaches them.
  units?.stages.forEach((s) => s.topics.forEach((t) => items.push({ title: t.title, kind: "Learning path", note: s.title, icon: s.icon, to: t.unit ? `/path#${t.unit}` : `/course/m/${t.module}` })));
  projects?.projects.forEach((p) => items.push({ title: p.title, kind: "Project", note: p.area, more: p.area, icon: "cube", to: `/projects/${p.id}` }));
  roadmap?.stages.forEach((s) => s.topics.forEach((t, i) => items.push({ title: t.title, kind: "AI roadmap", note: s.name, icon: "compass", to: `/learn/${s.id}/${i}` })));
  return items;
}

function rank(item, words) {
  let score = 0;
  for (const w of words) {
    const best = Math.max(...item.texts.map((t) => (t.startsWith(w) ? 4 : t.includes(" " + w) ? 3 : t.includes(w) ? 1 : 0)));
    if (!best) return 0;
    score += best;
  }
  return score + (item.locked ? 0 : 0.5);
}

export default function Search({ id, onClose }) {
  const [items, setItems] = useState(null);
  const [failed, setFailed] = useState(false);
  const [q, setQ] = useState("");
  const [at, setAt] = useState(0);
  const list = useRef(null);

  const load = () => {
    setFailed(false);
    loadAll(id).then((all) => setItems(all.map((x) => ({ ...x, texts: [x.title, tr(x.title), ...(x.more ? [x.more, tr(x.more)] : [])].map((t) => t.toLowerCase()) })))).catch(() => setFailed(true));
  };
  useEffect(load, [id]);

  const words = q.toLowerCase().split(/\s+/).filter(Boolean);
  const found = useMemo(() => {
    if (!items) return [];
    if (!words.length) return items.filter((x) => x.kind === "Page").slice(1);
    return items.map((x) => [rank(x, words), x]).filter(([r]) => r).sort((a, b) => b[0] - a[0]).slice(0, 30).map(([, x]) => x);
  }, [items, q]);
  useEffect(() => { setAt(0); }, [q]);
  useEffect(() => { list.current?.querySelector("[aria-selected=true]")?.scrollIntoView({ block: "nearest" }); }, [at]);

  const go = (x) => { onClose(); navigate(x.to); };
  const onKey = (e) => {
    if (e.key === "ArrowDown") { e.preventDefault(); setAt((n) => Math.min(n + 1, found.length - 1)); }
    if (e.key === "ArrowUp") { e.preventDefault(); setAt((n) => Math.max(n - 1, 0)); }
    if (e.key === "Enter" && found[at] && !e.nativeEvent.isComposing) { e.preventDefault(); go(found[at]); }
  };

  return (
    <Dialog onClose={onClose} side="top" label="Search">
      <div className="flex items-center gap-3 border-b border-line py-2 pr-2 pl-5">
        <Icon name="search" size={22} className="shrink-0 text-mute" />
        <input data-focus value={q} onChange={(e) => setQ(e.target.value)} onKeyDown={onKey} placeholder="Search lessons and challenges" aria-label="Search lessons and challenges"
          role="combobox" aria-expanded="true" aria-controls="search-list" aria-activedescendant={found[at] ? `search-${at}` : undefined} autoComplete="off"
          className="min-h-11 min-w-0 flex-1 bg-transparent text-lg" style={{ outline: "none" }} />
        <CloseButton onClick={onClose} />
      </div>
      <div ref={list} className="min-h-0 flex-1 overflow-y-auto p-2">
        {failed && <div className="p-6 text-center" role="alert"><p>Search didn't load. Check your connection.</p><button type="button" className="btn btn-white mt-3" onClick={load}>Try again</button></div>}
        {!items && !failed && <p className="p-6 text-center text-mute" role="status">Getting the list of lessons…</p>}
        {items && words.length > 0 && found.length === 0 && (
          <p className="p-6 text-center text-mute" role="status">Nothing has that name. Try one word, such as "loop" or "list".</p>
        )}
        {items && !words.length && <p className="px-3 pt-2 pb-1 text-sm text-mute">Go to</p>}
        <ul id="search-list" role="listbox" aria-label="Results">
          {found.map((x, i) => (
            <li key={x.to + x.title + x.note} id={`search-${i}`} role="option" aria-selected={i === at} onClick={() => go(x)} onPointerMove={() => i !== at && setAt(i)}
              className={`flex cursor-pointer items-center gap-3 rounded-xl px-3 py-2.5 ${i === at ? "bg-blue-soft" : ""}`}>
              <Icon name={x.icon} size={20} className="shrink-0 text-mute" />
              <span className="min-w-0 flex-1">
                <span className="block truncate">{x.title}</span>
                {x.kind !== "Page" && <span className="block truncate text-sm text-mute">{x.kind}{x.note && <>, <span>{x.note}</span></>}</span>}
              </span>
              {x.locked && <span className="flex shrink-0 items-center gap-1 text-sm text-mute"><Icon name="lock" size={15} /> Locked</span>}
            </li>
          ))}
        </ul>
      </div>
    </Dialog>
  );
}
