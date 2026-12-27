import { useEffect, useRef, useState } from "react";
import { api } from "../../api.js";
import { Confirm, Crumbs, ErrorState, Notice, Skeleton, toast, useLoad } from "../../academy/kit.jsx";
import { Link, navigate } from "../../router.jsx";
import { moment, sentence, type Role } from "../parts";
import { Marks, type State } from "./ContentList";
import { Fields } from "./Fields";
import Myanmar from "./Myanmar";
import { tidy, type Choices, type Kind, type Obj } from "./schema";

interface Version { id: number; state: string; author: string; at: string; has: boolean }
interface Item { id: string; doc: Obj; state: State; draft: boolean; base: number; hasOriginal: boolean; versions: Version[] }
interface Problem { where: string; text: string; note: boolean }
const DID: Record<string, string> = { live: "Published", draft: "Saved a draft", hidden: "Hidden", original: "Back to the original" };

export default function ContentEditor({ kind, id, account }: { kind: Kind; id: string; account: { username: string; role: Role } }) {
  const [data, error, retry] = useLoad(() => Promise.all([api.admin.contentChoices(), id === "new" ? null : api.admin.content(kind.id, id)]), []) as [[Choices, Item | null] | null, (Error & { status?: number }) | null, () => void];
  if (error) return <ErrorState title={error.status === 404 ? "There's nothing here" : undefined} error={sentence(error)} onRetry={error.status === 404 ? undefined : retry} back={[`/admin/content/${kind.id}`, "Back to the list"]} />;
  if (!data) return <Skeleton />;
  const blank: Item = { id: "new", doc: kind.blank(), state: "draft", draft: false, base: 0, hasOriginal: false, versions: [] };
  return <Editor kind={kind} first={data[1] || blank} choices={data[0]} account={account} />;
}

// Text that isn't saved yet is kept in this browser, so closing the page or
// going back loses nothing.
const box = {
  key: (user: string, kind: string, id: string) => `academy-edit:${user}:${kind}/${id}`,
  get(key: string, base: number): Obj | null { try { const x = JSON.parse(localStorage.getItem(key) || "null"); return x?.base === base ? x.doc : null; } catch { return null; } },
  set(key: string, base: number, doc: Obj | null) { try { if (doc) localStorage.setItem(key, JSON.stringify({ base, doc })); else localStorage.removeItem(key); } catch {} },
};

function Editor({ kind, first, choices, account }: { kind: Kind; first: Item; choices: Choices; account: { username: string; role: Role } }) {
  const admin = account.role === "admin", isNew = first.id === "new";
  const key = box.key(account.username, kind.id, first.id);
  const [item, setItem] = useState(first);
  const [kept, setKept] = useState(() => box.get(key, first.base));
  const [doc, setDoc] = useState<Obj>(kept || first.doc);
  const [round, setRound] = useState(0); // a new form when the text comes from elsewhere
  const [dirty, setDirty] = useState(!!kept);
  const [busy, setBusy] = useState("");
  const [wrong, setWrong] = useState("");
  const [found, setFound] = useState<Problem[] | null>(null);
  const [ask, setAsk] = useState<"" | "hidden" | "original" | "discard">("");
  const says = useRef<HTMLDivElement>(null);
  const live = item.state !== "draft" && item.state !== "hidden";

  useEffect(() => { if (!dirty) return; const t = setTimeout(() => box.set(key, item.base, doc), 400); return () => { clearTimeout(t); box.set(key, item.base, doc); }; }, [doc, dirty]);
  useEffect(() => { if (wrong || found) says.current?.scrollIntoView({ block: "center" }); }, [wrong, found]);

  const edit = (d: Obj) => { setDoc(d); setDirty(true); setFound(null); };
  const load = (d: Obj, changed: boolean) => { setDoc(d); setRound((n) => n + 1); setDirty(changed); setKept(null); setFound(null); setWrong(""); if (!changed) saved(); };
  // The timer above may still be waiting, so its copy goes after it.
  const saved = () => { setDirty(false); setTimeout(() => box.set(key, 0, null)); };

  async function act(name: string, run: () => Promise<void>) {
    setBusy(name); setWrong(""); setFound(null);
    try { await run(); } catch (e) { const p = (e as { data?: { problems?: Problem[] } }).data?.problems; setFound(p || null); setWrong(sentence(e)); } finally { setBusy(""); }
  }
  const save = (publish: boolean) => act(publish ? "publish" : "save", async () => {
    const next: Item & { problems: Problem[] } = await api.admin.saveContent(kind.id, item.id, { doc: tidy(kind, doc), publish, base: item.base });
    saved();
    toast(publish ? "Published" : "Draft saved");
    if (isNew) { history.replaceState(null, "", `/admin/content/${kind.id}/${next.id}`); dispatchEvent(new PopStateEvent("popstate")); return; }
    setItem(next); setKept(null); setDoc(next.doc); setFound(next.problems.length ? next.problems : null);
  });
  const check = () => act("check", async () => setFound((await api.admin.checkContent(kind.id, item.id, { doc: tidy(kind, doc) })).problems));
  const change = (state: string) => { setAsk(""); return act("state", async () => {
    const next = await api.admin.contentState(kind.id, item.id, state, item.base);
    saved();
    toast(state === "hidden" ? "Hidden from learners" : state === "discard" ? "Draft deleted" : "Back on the site");
    if (next.gone) return navigate(`/admin/content/${kind.id}`);
    setItem(next); if (state !== "hidden") load(next.doc, false);
  }); };
  const open = (v: string) => act("open", async () => { load((await api.admin.contentVersion(kind.id, item.id, v)).doc, true); toast("Loaded. Publish it to use it."); scrollTo(0, 0); });

  const fixed = !kind.create; // the Python course can't be hidden
  const stop = found?.filter((p) => !p.note) || [];
  return (
    <>
      <Crumbs items={[["/admin/content", "Content"], [`/admin/content/${kind.id}`, kind.many], [null, isNew ? kind.create : doc.title || item.id]]} />
      <header className="mb-6 flex flex-wrap items-center gap-x-4 gap-y-2">
        <h1 className="min-w-0 text-[26px] leading-tight sm:text-3xl">{isNew ? kind.create : doc.title || kind.one}</h1>
        {!isNew && <Marks state={item.state} draft={item.draft} />}
        {live && kind.view && <Link to={kind.view(item.id)} className="link">See it on the site</Link>}
      </header>
      {kept && <Notice className="mb-5"><p>These are your changes from last time. They aren't saved yet.</p><button type="button" className="link mt-1 min-h-11" onClick={() => load(first.doc, false)}>Throw them away</button></Notice>}
      {!choices.runner && <Notice tone="orange" className="mb-5">The sandbox is off, so anything with code can be saved as a draft but not published.</Notice>}

      <div className="flex flex-col gap-5" key={round}>
        {kind.sections.map((s) => (
          <section key={s.title} className="card" aria-label={s.title}>
            <h2 className="text-lg">{s.title}</h2>{s.help && <p className="text-[15px] text-mute">{s.help}</p>}
            <div className="mt-4"><Fields fields={s.fields} value={doc} onChange={edit} form={{ isNew, id: item.id, choices, root: doc }} /></div>
          </section>
        ))}
      </div>

      <div ref={says} className="mt-5 empty:hidden" aria-live="polite">
        {(wrong || found) && <Notice tone={wrong || stop.length ? "red" : "green"} icon={wrong || stop.length ? "alert" : "check"}>
          <p>{wrong || (stop.length ? "This has to be fixed before it can go live." : "Everything works. It can go live.")}</p>
          {!!found?.length && <ul className="mt-2 flex list-disc flex-col gap-1.5 pl-5">{found.map((p, i) => <li key={i}><b className="font-semibold">{p.where}:</b> <span className="whitespace-pre-wrap">{p.text}</span></li>)}</ul>}
        </Notice>}
      </div>

      <div className="save-bar">
        <span className="mr-auto text-[15px] text-mute" role="status">{busy === "publish" || busy === "check" ? "Running the code in the sandbox…" : dirty ? "Not saved yet" : isNew ? "" : "Saved"}</span>
        <button type="button" className="btn btn-white" disabled={!!busy} onClick={check}>{busy === "check" ? "Checking…" : "Check"}</button>
        <button type="button" className="btn btn-white" disabled={!!busy || !dirty} onClick={() => save(false)}>{busy === "save" ? "Saving…" : "Save a draft"}</button>
        {admin && <button type="button" className="btn btn-primary" disabled={!!busy || (!dirty && !item.draft && item.state !== "draft")} onClick={() => save(true)}>{busy === "publish" ? "Publishing…" : "Publish"}</button>}
      </div>
      {!admin && <p className="mt-3 text-[15px] text-mute">An administrator publishes your drafts.</p>}

      {!isNew && (
        <div className="mt-8 grid items-start gap-5 lg:grid-cols-2">
          <section className="card" aria-labelledby="hist-h">
            <h2 id="hist-h" className="text-lg">History</h2>
            <ul className="mt-2 divide-y divide-line">
              {item.versions.map((v) => <li key={v.id} className="flex min-h-12 items-center justify-between gap-3 py-1"><span><span className="block">{DID[v.state]}</span><span className="block text-[15px] text-mute" translate="no">{v.author}, {moment(v.at)}</span></span>{v.has && v.state !== "hidden" && <button type="button" className="link min-h-11 px-1" disabled={!!busy} onClick={() => open(String(v.id))} aria-label={`Open the version of ${moment(v.at)}`}>Open</button>}</li>)}
              {item.hasOriginal && <li className="flex min-h-12 items-center justify-between gap-3 py-1"><span>The original</span><button type="button" className="link min-h-11 px-1" disabled={!!busy} onClick={() => open("original")} aria-label="Open the original">Open</button></li>}
            </ul>
          </section>
          {(admin || item.draft) && <section className="card" aria-labelledby="more-h">
            <h2 id="more-h" className="text-lg">On the site</h2>
            <div className="mt-3 flex flex-wrap gap-2">
              {admin && item.state === "hidden" && <button type="button" className="btn btn-white" disabled={!!busy} onClick={() => change("shown")}>Show it again</button>}
              {admin && live && !fixed && <button type="button" className="btn btn-white" disabled={!!busy} onClick={() => setAsk("hidden")}>Hide from learners</button>}
              {admin && item.hasOriginal && item.state === "edited" && <button type="button" className="btn btn-white" disabled={!!busy} onClick={() => setAsk("original")}>Go back to the original</button>}
              {item.draft && <button type="button" className="btn btn-white" disabled={!!busy} onClick={() => setAsk("discard")}>Delete the draft</button>}
            </div>
            <p className="mt-3 text-[15px] text-mute">Hiding deletes nothing. Learners keep the XP they earned.</p>
          </section>}
        </div>
      )}
      {!isNew && admin && live && !dirty && !item.draft && <Myanmar key={item.base} kind={kind} doc={item.doc} />}

      {ask === "hidden" && <Confirm title="Hide this from learners?" stay="Keep it" go="Hide" onStay={() => setAsk("")} onGo={() => change("hidden")}>They can't open it any more. You can show it again at any time.</Confirm>}
      {ask === "original" && <Confirm title="Go back to the original?" stay="Keep the edits" go="Go back" onStay={() => setAsk("")} onGo={() => change("original")}>Learners get the built-in text again. Your version stays in the history; a draft is deleted.</Confirm>}
      {ask === "discard" && <Confirm title="Delete this draft?" stay="Keep it" go="Delete" onStay={() => setAsk("")} onGo={() => change("discard")}>The draft can't be brought back. What learners see doesn't change.</Confirm>}
    </>
  );
}
