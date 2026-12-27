import { useEffect, useState } from "react";
import { api } from "../../api.js";
import { Notice, toast } from "../../academy/kit.jsx";
import { addTexts, missingTexts } from "../../i18n/index.js";
import { sentence } from "../parts";
import { prose, type Kind, type Obj } from "./schema";

// The parts of an item that have no Myanmar text yet. Until they do, learners
// who read Myanmar see them in English.
export default function Myanmar({ kind, doc }: { kind: Kind; doc: Obj }) {
  const [missing, setMissing] = useState<string[] | null>(null);
  const [my, setMy] = useState<Record<string, string>>({});
  const [busy, setBusy] = useState(false);
  const [wrong, setWrong] = useState("");
  useEffect(() => { missingTexts(prose(kind, doc)).then(setMissing, () => setMissing([])); }, []);
  if (!missing?.length) return null;
  const done = Object.fromEntries(Object.entries(my).filter(([, v]) => v.trim()));
  const n = Object.keys(done).length;
  async function save() {
    setBusy(true); setWrong("");
    try { await api.admin.translate(done); addTexts(done); setMissing(missing!.filter((s) => !(s in done))); setMy({}); toast("Translations saved"); } catch (e) { setWrong(sentence(e)); } finally { setBusy(false); }
  }
  return (
    <section className="card mt-5" aria-labelledby="my-h">
      <h2 id="my-h" className="text-lg">Myanmar text</h2>
      <p className="text-[15px] text-mute">These parts have no translation yet, so everyone sees them in English. Keep the `code` marks and the numbers as they are.</p>
      <ul className="mt-4 flex flex-col gap-4">
        {missing.map((s, i) => <li key={s} className="grid gap-2 lg:grid-cols-2"><p id={`my-${i}`} className="max-h-60 overflow-y-auto rounded-xl bg-page px-3.5 py-2 whitespace-pre-wrap" translate="no" tabIndex={s.length > 500 ? 0 : undefined}>{s}</p>
          <textarea lang="my" className="field w-full" rows={Math.min(8, 2 + Math.floor(s.length / 70))} aria-label="Myanmar text" aria-describedby={`my-${i}`} value={my[s] || ""} onChange={(e) => setMy({ ...my, [s]: e.target.value })} /></li>)}
      </ul>
      {wrong && <Notice tone="red" role="alert" className="mt-4">{wrong}</Notice>}
      <button type="button" className="btn btn-primary mt-4" disabled={busy || n === 0} onClick={save}>{busy ? "Saving…" : "Save the translations"}</button>
    </section>
  );
}
