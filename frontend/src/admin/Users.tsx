import { useEffect, useState } from "react";
import { api } from "../api.js";
import { Icon } from "../academy/icons.jsx";
import { Confirm, EmptyState, ErrorState, Skeleton, toast, useLoad } from "../academy/kit.jsx";
import { fmt } from "../academy/ui.jsx";
import { Pager, ROLE, day, sentence, type Role } from "./parts";

interface User { username: string; name: string; role: Role; suspended: boolean; createdAt: string; lastActive: string | null; xp: number; level: number; lessons: number; solved: number }
type Ask = { user: User; role?: Role; suspended?: boolean };

const CAN: Record<Role, string> = {
  student: "A student can only learn. They lose the Admin page.",
  instructor: "An instructor can see the numbers, read and review submissions, and write drafts of the content.",
  admin: "An admin can do everything here, including changing roles and suspending accounts.",
};

export default function Users({ me }: { me: string }) {
  const [q, setQ] = useState("");
  const [f, setF] = useState({ q: "", role: "", page: 1 });
  useEffect(() => { const t = setTimeout(() => setF((x) => (x.q === q.trim() ? x : { ...x, q: q.trim(), page: 1 })), 300); return () => clearTimeout(t); }, [q]);
  const [loaded, error, retry] = useLoad(() => api.admin.users(f), [f]) as [{ users: User[]; total: number; size: number } | null, Error | null, () => void];
  const [changed, setChanged] = useState<Record<string, User>>({});
  const [ask, setAsk] = useState<Ask | null>(null);
  useEffect(() => { setChanged({}); }, [loaded]);

  async function go() {
    const { user, ...patch } = ask!;
    setAsk(null);
    try {
      const r = await api.admin.patchUser(user.username, patch) as { user: User };
      setChanged((c) => ({ ...c, [user.username]: r.user }));
      toast("Account changed");
    } catch (e) { toast(sentence(e), "red"); }
  }
  return (
    <>
      <div className="mb-5 grid gap-2 sm:grid-cols-[minmax(0,1fr)_220px]" role="search">
        <label className="relative"><span className="sr-only">Search accounts</span><Icon name="search" size={20} className="pointer-events-none absolute top-3 left-3 text-mute" />
          <input type="search" className="field w-full pl-10" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search by username or name" maxLength={60} /></label>
        <label><span className="sr-only">Role</span><select className="field w-full" value={f.role} onChange={(e) => setF({ ...f, role: e.target.value, page: 1 })}><option value="">Any role</option>{Object.entries(ROLE).map(([r, t]) => <option key={r} value={r}>{t}</option>)}<option value="suspended">Suspended</option></select></label>
      </div>
      {error ? <ErrorState error={error.message} onRetry={retry} /> : !loaded ? <Skeleton shape="list">Loading the accounts…</Skeleton>
        : loaded.users.length === 0 ? <div className="card"><EmptyState action={null} mood="wow" title="No accounts match">Guests have no account, so they aren't listed here.</EmptyState></div>
        : <ul className="card divide-y divide-line p-0">
            {loaded.users.map((x) => changed[x.username] || x).map((u) => (
              <li key={u.username} className="flex flex-wrap items-center gap-x-5 gap-y-3 px-5 py-4">
                <div className="min-w-0 flex-[1_1_260px]">
                  <p className="flex flex-wrap items-center gap-2"><b className="font-semibold" translate="no">{u.username}</b>{u.suspended && <span className="chip bg-red-soft text-red-ink"><Icon name="lock" size={14} />Suspended</span>}{u.username === me && <span className="chip bg-blue-soft text-blue-ink">This is you</span>}</p>
                  <p className="text-[15px] text-mute">{u.name}</p>
                  <p className="mt-1 flex flex-wrap gap-x-4 text-[15px] text-mute"><span>Level {u.level}</span><span className="tabular-nums">{fmt(u.xp)} XP</span><span>{u.lessons === 1 ? "1 lesson" : `${u.lessons} lessons`}</span><span>{u.solved} solved</span></p>
                </div>
                <p className="flex-[0_1_170px] text-[15px] text-mute"><span className="block">Joined {day(u.createdAt)}</span><span className="block">{u.lastActive ? <>Active {day(u.lastActive)}</> : "Not active yet"}</span></p>
                <div className="flex flex-wrap gap-2">
                  <label><span className="sr-only">Role of {u.username}</span>
                    <select className="field" value={u.role} disabled={u.username === me} onChange={(e) => setAsk({ user: u, role: e.target.value as Role })}>{Object.entries(ROLE).map(([r, t]) => <option key={r} value={r}>{t}</option>)}</select></label>
                  <button type="button" className="btn btn-white" disabled={u.username === me} onClick={() => setAsk({ user: u, suspended: !u.suspended })}>{u.suspended ? "Restore" : "Suspend"}</button>
                </div>
              </li>
            ))}
          </ul>}
      {loaded && <Pager page={f.page} total={loaded.total} size={loaded.size} onPage={(page) => setF({ ...f, page })} />}
      {ask && (
        <Confirm title={ask.role ? `Change the role of ${ask.user.username}?` : ask.suspended ? `Suspend ${ask.user.username}?` : `Restore ${ask.user.username}?`}
          stay="Cancel" go={ask.role ? "Change the role" : ask.suspended ? "Suspend" : "Restore"} onStay={() => setAsk(null)} onGo={go}>
          {ask.role ? CAN[ask.role] : ask.suspended ? "They are signed out everywhere and can't sign in. Their progress is kept, and you can restore the account at any time." : "They can sign in again and go on where they stopped."}
        </Confirm>
      )}
    </>
  );
}
