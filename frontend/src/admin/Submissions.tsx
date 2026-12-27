import { useState, type FormEvent } from "react";
import { api } from "../api.js";
import { CodeView, Rich } from "../academy/code.jsx";
import { Icon } from "../academy/icons.jsx";
import { EmptyState, ErrorState, Notice, PageHeader, Skeleton, toast, useLoad } from "../academy/kit.jsx";
import { Link, navigate } from "../router.jsx";
import { Choice, Pager, Verdict, moment, sentence } from "./parts";

type V = "good" | "changes";
interface Review { verdict: V; feedback: string; reviewer: string; at: string }
interface Row { id: number; challengeId: string; title: string; learner: string; username?: string; ok: boolean; passed: number; total: number; at: string; review: Review | null }

const KEY = "admin-submissions"; // the filters, so that going back finds the same list
const saved = () => { try { return JSON.parse(sessionStorage.getItem(KEY) || "null"); } catch { return null; } };

export function SubmissionList() {
  const [f, setF] = useState<{ status: string; kind: string; page: number }>(() => saved() || { status: "waiting", kind: "projects", page: 1 });
  const change = (x: Partial<typeof f>) => { const n = { ...f, page: 1, ...x }; setF(n); try { sessionStorage.setItem(KEY, JSON.stringify(n)); } catch { /* not kept */ } };
  const [data, error, retry] = useLoad(() => api.admin.submissions(f), [f]) as [{ submissions: Row[]; total: number; size: number } | null, Error | null, () => void];
  return (
    <>
      <div className="mb-5 flex flex-wrap gap-3">
        <Choice label="Review" value={f.status} onChange={(status) => change({ status })} options={[["waiting", "Waiting"], ["reviewed", "Reviewed"], ["all", "All"]]} />
        <Choice label="Kind of work" value={f.kind} onChange={(kind) => change({ kind })} options={[["projects", "Projects"], ["exercises", "Exercises"], ["all", "Both"]]} />
      </div>
      {error ? <ErrorState error={error.message} onRetry={retry} /> : !data ? <Skeleton shape="list">Loading the submissions…</Skeleton>
        : data.submissions.length === 0 ? <div className="card"><EmptyState action={null} mood="happy" title={f.status === "waiting" ? "Nothing is waiting" : "No submissions here"}>Each learner's newest submission to a challenge appears here.</EmptyState></div>
        : <ul className="card divide-y divide-line p-0">
            {data.submissions.map((s) => (
              <li key={s.id}>
                <Link to={`/admin/submissions/${s.id}`} className="flex flex-wrap items-center gap-x-4 gap-y-1 px-5 py-3.5 hover:bg-page">
                  <span className="min-w-0 flex-[1_1_220px]"><span className="block font-semibold">{s.title}</span><span className="block text-[15px] text-mute" translate="no">{s.learner}{s.username && ` (${s.username})`}</span></span>
                  <span className={`text-[15px] ${s.ok ? "text-green-ink" : "text-red-ink"}`}>{s.passed} of {s.total} tests</span>
                  <span className="text-[15px] text-mute" translate="no">{moment(s.at)}</span>
                  <Verdict v={s.review?.verdict || null} />
                </Link>
              </li>
            ))}
          </ul>}
      {data && <Pager page={f.page} total={data.total} size={data.size} onPage={(page) => change({ page })} />}
    </>
  );
}

interface One { submission: Row; code: string; error: string; results: { name: string; ok: boolean; msg?: string }[]; task: { description: string; requirements: string[] } }

export function SubmissionPage({ id }: { id: string }) {
  const [data, error, retry] = useLoad(() => api.admin.submission(id), [id]) as [One | null, Error | null, () => void];
  if (error) return <ErrorState error={sentence(error)} onRetry={retry} back={["/admin/submissions", "Back to the submissions"]} />;
  if (!data) return <Skeleton>Loading the submission…</Skeleton>;
  const s = data.submission, failed = data.results.filter((t) => !t.ok);
  return (
    <>
      <PageHeader title={s.title} crumbs={[["/admin", "Admin"], ["/admin/submissions", "Submissions"], [null, s.title]]}><span translate="no">{s.learner}{s.username && ` (${s.username})`}, {moment(s.at)}</span></PageHeader>
      <div className="grid items-start gap-5 lg:grid-cols-[minmax(0,1.5fr)_minmax(0,1fr)]">
        <div className="flex min-w-0 flex-col gap-5">
          <section aria-labelledby="code-h"><h2 id="code-h" className="mb-3 text-xl">Code</h2><CodeView code={data.code.trimEnd()} numbers className="max-h-[70vh] overflow-auto" /></section>
          {data.task.description && (
            <details className="card"><summary className="cursor-pointer font-semibold">The task</summary>
              <Rich text={data.task.description} className="mt-3" />
              {data.task.requirements.length > 0 && <ul className="mt-3 list-disc pl-5">{data.task.requirements.map((r, i) => <li key={i}><Rich text={r} /></li>)}</ul>}
            </details>
          )}
        </div>
        <div className="flex min-w-0 flex-col gap-5">
          <section className="card" aria-labelledby="tests-h">
            <h2 id="tests-h" className="card-title flex items-center gap-2"><Icon name={s.ok ? "check" : "x"} size={20} className={s.ok ? "text-green" : "text-red"} /><span>{s.passed} of {s.total} tests passed</span></h2>
            {data.error && <pre className="mt-3 rounded-lg bg-red-soft p-3 font-mono text-sm whitespace-pre-wrap text-red-ink" translate="no">{data.error}</pre>}
            {failed.length > 0 && <ul className="mt-3 flex flex-col gap-1.5 text-[15px]" translate="no">{failed.map((t, i) => <li key={i} className="text-red-ink">{t.name}{t.msg && `: ${t.msg}`}</li>)}</ul>}
          </section>
          <ReviewForm id={id} old={s.review} />
        </div>
      </div>
    </>
  );
}

function ReviewForm({ id, old }: { id: string; old: Review | null }) {
  const [verdict, setVerdict] = useState<V | "">(old?.verdict || "");
  const [text, setText] = useState(old?.feedback || "");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  async function save(e: FormEvent) {
    e.preventDefault();
    if (!verdict) return setError("Choose a result first.");
    if (verdict === "changes" && !text.trim()) return setError("Say what to change, so the learner knows what to do.");
    setBusy(true); setError("");
    try { await api.admin.review(id, verdict, text); toast("Review sent"); navigate("/admin/submissions"); } catch (err) { setError(sentence(err)); setBusy(false); }
  }
  return (
    <form className="card flex flex-col gap-4" onSubmit={save}>
      <div><h2 className="card-title">Your review</h2><p className="text-[15px] text-mute">The learner gets a notification. Your name isn't shown, and their XP doesn't change.</p></div>
      {old && <p className="text-[15px] text-mute" translate="no">{old.reviewer}, {moment(old.at)}</p>}
      <fieldset className="flex flex-col gap-2"><legend className="mb-1.5 font-medium">Result</legend>
        {([["good", "Looks good"], ["changes", "Needs changes"]] as [V, string][]).map(([v, label]) => <label key={v} className="flex min-h-11 cursor-pointer items-center gap-3 rounded-xl border border-line px-3.5 has-checked:border-primary has-checked:bg-blue-soft"><input type="radio" name="verdict" className="size-4 accent-primary" checked={verdict === v} onChange={() => { setVerdict(v); setError(""); }} />{label}</label>)}
      </fieldset>
      <div><label htmlFor="fb" className="font-medium">Feedback</label><textarea id="fb" className="field mt-1.5 w-full" rows={6} maxLength={2000} value={text} onChange={(e) => setText(e.target.value)} /></div>
      {error && <Notice tone="red" role="alert">{error}</Notice>}
      <button className="btn btn-primary" disabled={busy}>{busy ? "Sending…" : old ? "Update the review" : "Send the review"}</button>
    </form>
  );
}
