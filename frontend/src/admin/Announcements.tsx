import { useState, type FormEvent } from "react";
import { api } from "../api.js";
import { Confirm, ErrorState, Notice, Skeleton, toast, useLoad } from "../academy/kit.jsx";
import { Field, day, sentence } from "./parts";

interface News { id: number; title: string; text: string; author: string; createdAt: string; until: string | null }

export default function Announcements() {
  const [data, error, retry] = useLoad(() => api.admin.announcements(), []) as [{ announcements: News[] } | null, Error | null, () => void];
  const [f, setF] = useState({ title: "", text: "", days: 7 });
  const [wrong, setWrong] = useState("");
  const [busy, setBusy] = useState(false);
  const [drop, setDrop] = useState<News | null>(null);
  async function send(e: FormEvent) {
    e.preventDefault();
    setBusy(true); setWrong("");
    try { await api.admin.announce(f); setF({ title: "", text: "", days: 7 }); toast("Announcement published"); retry(); } catch (err) { setWrong(sentence(err)); } finally { setBusy(false); }
  }
  async function remove() {
    const n = drop!;
    setDrop(null);
    try { await api.admin.unannounce(n.id); toast("Announcement taken down"); retry(); } catch (e) { toast(sentence(e), "red"); }
  }
  return (
    <div className="grid items-start gap-6 lg:grid-cols-2">
      <form className="card flex flex-col gap-4" onSubmit={send}>
        <div><h2 className="card-title">New announcement</h2><p className="text-[15px] text-mute">Every learner sees it under the bell. It isn't translated, so write it in the languages your learners read.</p></div>
        <Field id="n-title" label="Title"><input id="n-title" className="field w-full" value={f.title} onChange={(e) => setF({ ...f, title: e.target.value })} maxLength={80} required /></Field>
        <Field id="n-text" label="Message"><textarea id="n-text" className="field w-full" rows={4} value={f.text} onChange={(e) => setF({ ...f, text: e.target.value })} maxLength={500} required /></Field>
        <Field id="n-days" label="Show it for"><select id="n-days" className="field w-full" value={f.days} onChange={(e) => setF({ ...f, days: Number(e.target.value) })}><option value={1}>1 day</option><option value={7}>7 days</option><option value={30}>30 days</option><option value={0}>Until I take it down</option></select></Field>
        {wrong && <Notice tone="red" role="alert">{wrong}</Notice>}
        <button className="btn btn-primary" disabled={busy}>{busy ? "Publishing…" : "Publish"}</button>
      </form>
      <section aria-labelledby="old-h">
        <h2 id="old-h" className="mb-3 text-xl">Published</h2>
        {error ? <ErrorState error={error.message} onRetry={retry} /> : !data ? <Skeleton shape="lines" /> : data.announcements.length === 0 ? <p className="text-mute">Nothing yet.</p> : (
          <ul className="card divide-y divide-line p-0">
            {data.announcements.map((n) => {
              const over = !!n.until && new Date(n.until) < new Date();
              return (
                <li key={n.id} className="px-5 py-4">
                  <h3 className="font-semibold" translate="no">{n.title}</h3><p className="whitespace-pre-wrap" translate="no">{n.text}</p>
                  <div className="mt-2 flex flex-wrap items-center justify-between gap-3 text-[15px] text-mute">
                    <span className="flex flex-wrap gap-x-4"><span translate="no">{n.author}, {day(n.createdAt)}</span><span>{over ? "No longer shown" : n.until ? <>Shown until {day(n.until)}</> : "Shown until you take it down"}</span></span>
                    <button type="button" className="btn btn-white min-h-10 px-3" onClick={() => setDrop(n)}>Take down</button>
                  </div>
                </li>
              );
            })}
          </ul>
        )}
      </section>
      {drop && <Confirm title="Take down this announcement?" stay="Keep it" go="Take down" onStay={() => setDrop(null)} onGo={remove}>It disappears from every learner's notifications and can't be brought back.</Confirm>}
    </div>
  );
}
