import { api } from "../api.js";
import { ErrorState, Skeleton, useLoad } from "../academy/kit.jsx";
import { kindOf } from "./content/schema";
import { ROLE, moment, type Role } from "./parts";

interface Entry { id: number; actor: string; action: string; target: string; detail: string; at: string }
const ACTION: Record<string, string> = { suspend: "Suspended", restore: "Restored", announce: "Published an announcement", unannounce: "Took down an announcement",
  "content-live": "Published", "content-hidden": "Hid", "content-original": "Went back to the original", translate: "Added Myanmar text" };

// Who changed what, newest first. Nothing on the site can edit it.
export default function Log() {
  const [data, error, retry] = useLoad(() => api.admin.log(), []) as [{ log: Entry[] } | null, Error | null, () => void];
  if (error) return <ErrorState error={error.message} onRetry={retry} />;
  if (!data) return <Skeleton shape="list">Loading the changes…</Skeleton>;
  return (
    <>
      <p className="mb-4 text-mute">The last 100 changes to accounts, announcements and content.</p>
      <div className="card overflow-x-auto p-0" tabIndex={0} role="region" aria-label="Changes">
        <table className="admin-table">
          <thead><tr><th scope="col">When</th><th scope="col">Who</th><th scope="col">What</th><th scope="col">On</th></tr></thead>
          <tbody>{data.log.map((l) => <tr key={l.id}><td translate="no">{moment(l.at)}</td><td>{l.actor === "server" ? <span>From the terminal</span> : <span translate="no">{l.actor}</span>}</td><td>{l.action === "role" ? <><span>New role:</span> <span>{ROLE[l.detail as Role]}</span></> : ACTION[l.action] || l.action}{l.action.startsWith("content-") && <span className="ml-3 text-mute">{kindOf(l.detail)?.one}</span>}</td><td translate="no">{l.target}</td></tr>)}</tbody>
        </table>
      </div>
    </>
  );
}
