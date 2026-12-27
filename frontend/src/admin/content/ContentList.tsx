import { useEffect, useState } from "react";
import { api } from "../../api.js";
import { ErrorState, Skeleton, useLoad } from "../../academy/kit.jsx";
import { Icon } from "../../academy/icons.jsx";
import { Link, navigate } from "../../router.jsx";
import { Pager, day } from "../parts";
import { KINDS, type Kind } from "./schema";

interface Row { id: string; title: string; group: string; state: State; draft: boolean; by?: string; at?: string }
export type State = "original" | "edited" | "new" | "hidden" | "draft";
const STATE: Record<State, [string, string] | null> = { original: null, edited: ["Edited", "bg-blue-soft text-blue-ink"], new: ["Added", "bg-green-soft text-green-ink"], hidden: ["Hidden", "bg-locked text-ink"], draft: ["Not published", "bg-orange-soft text-orange-ink"] };

export function Marks({ state, draft }: { state: State; draft: boolean }) {
  const s = STATE[state];
  return <>{s && <span className={`chip shrink-0 ${s[1]}`}>{s[0]}</span>}{draft && state !== "draft" && <span className="chip shrink-0 bg-orange-soft text-orange-ink">Draft waiting</span>}</>;
}

// What you looked for stays while you open an item and come back.
const kept: Record<string, { q: string; group: string; state: string; page: number }> = {};

export default function ContentList({ kind }: { kind: Kind }) {
  const [f, setF] = useState(() => kept[kind.id] || { q: "", group: "", state: "", page: 1 });
  const [q, setQ] = useState(f.q);
  const change = (p: Partial<typeof f>) => setF((was) => ({ ...was, page: 1, ...p }));
  useEffect(() => { kept[kind.id] = f; }, [f]);
  useEffect(() => { const t = setTimeout(() => q !== f.q && change({ q }), 300); return () => clearTimeout(t); }, [q]);
  const [data, error, retry] = useLoad(() => api.admin.contentList(kind.id, f), [f]) as [{ items: Row[]; total: number; page: number; size: number; groups: string[] } | null, Error | null, () => void];
  const [groups, setGroups] = useState<string[]>([]);
  useEffect(() => { if (data) setGroups(data.groups); }, [data]);
  return (
    <>
      <label className="mb-5 block sm:hidden"><span className="font-medium">What to edit</span><select className="field mt-1.5 w-full" value={kind.id} onChange={(e) => navigate(`/admin/content/${e.target.value}`)}>{KINDS.map((k) => <option key={k.id} value={k.id}>{k.many}</option>)}</select></label>
      <nav className="kind-nav" aria-label="What to edit">{KINDS.map((k) => <Link key={k.id} to={`/admin/content/${k.id}`} aria-current={k.id === kind.id ? "page" : undefined}>{k.many}</Link>)}</nav>
      <div className="mb-4 flex flex-wrap items-end justify-between gap-4">
        <div className="max-w-[60ch]"><h2 className="text-xl">{kind.many}</h2><p className="text-mute">{kind.about}</p></div>
        {kind.create && <Link to={`/admin/content/${kind.id}/new`} className="btn btn-primary">{kind.create}</Link>}
      </div>
      <div className="mb-4 flex flex-wrap gap-3">
        <input type="search" className="field min-w-0 flex-1 basis-56" placeholder="Search by title" aria-label="Search by title" value={q} onChange={(e) => setQ(e.target.value)} />
        {(groups.length > 1 || f.group) && <select className="field max-w-full flex-1 basis-48" aria-label="Part" value={f.group} onChange={(e) => change({ group: e.target.value })}><option value="">All parts</option>{groups.map((g) => <option key={g}>{g}</option>)}</select>}
        <select className="field" aria-label="Show" value={f.state} onChange={(e) => change({ state: e.target.value })}><option value="">Everything</option><option value="changed">Changed here</option><option value="draft">With a draft</option><option value="hidden">Hidden</option></select>
      </div>
      {error ? <ErrorState error={error.message} onRetry={retry} /> : !data ? <Skeleton shape="list" /> : data.total === 0 ? <p className="card text-mute">Nothing matches.</p> : (
        <>
          <ul className="card divide-y divide-line overflow-hidden p-0">
            {data.items.map((x) => (
              <li key={x.id}>
                <Link to={`/admin/content/${kind.id}/${x.id}`} className="flex min-h-14 flex-wrap items-center gap-x-4 gap-y-1 px-5 py-2.5 transition-colors hover:bg-page">
                  <span className="min-w-0 flex-1 basis-56"><span className="block">{x.title || x.id}</span>{(x.group || x.by) && <span className="flex flex-wrap gap-x-4 text-[15px] text-mute">{x.group && <span>{x.group}</span>}{x.by && <span translate="no">{x.by}, {day(x.at!)}</span>}</span>}</span>
                  <Marks state={x.state} draft={x.draft} /><Icon name="chevron" size={16} className="shrink-0 text-mute" />
                </Link>
              </li>
            ))}
          </ul>
          <Pager page={data.page} total={data.total} size={data.size} onPage={(page) => setF({ ...f, page })} words={["Previous", "Next"]} />
        </>
      )}
    </>
  );
}
