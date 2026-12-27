import { useState } from "react";
import { api } from "../api.js";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { CodeView } from "./code.jsx";
import { EmptyState, ErrorState, Notice, PageHeader, Skeleton, toast, useLoad } from "./kit.jsx";
import { DifficultyBadge, StatusIcon } from "./Practice.jsx";
import { unitProgress } from "./ui.jsx";
import { locale } from "../i18n/index.js";

// Units a project builds on that the learner hasn't finished. Advice, not a lock.
export const missingUnits = (needs, course, me) => {
  const done = new Set(me.completed);
  return (needs || []).map((n) => course.units.find((u) => u.id === n)).filter((u) => u && unitProgress(u, done) < u.lessons.length);
};

export function ProjectRow({ p, course, me }) {
  const missing = missingUnits(p.needs, course, me);
  return (
    <li>
      <Link to={`/projects/${p.id}`} className="flex items-start gap-4 rounded-2xl p-4 transition-colors hover:bg-page sm:p-5">
        <StatusIcon status={p.status} />
        <span className="min-w-0 flex-1">
          <span className="flex flex-wrap items-center gap-x-3 gap-y-1"><span className="text-[17px] font-semibold">{p.title}</span><DifficultyBadge d={p.difficulty} /></span>
          <span className="mt-1 block text-mute">{p.text}</span>
          <span className="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-[15px] text-mute">
            <span>{p.area}</span><span>About {p.hours} hours</span>
            {p.status !== "solved" && missing.length > 0 && <span>First learn: {missing.map((u, i) => <span key={u.id}>{i > 0 && ", "}<span>{u.title}</span></span>)}</span>}
          </span>
        </span>
        <span className="hidden shrink-0 text-yellow-ink sm:block">+{p.xp} XP</span>
      </Link>
    </li>
  );
}

// ---------- /projects ----------

export function ProjectsHome({ id, course, me }) {
  const [data, error, retry] = useLoad(() => api.projects(id), [id, me.xp]);
  if (error) return <ErrorState title="The projects didn't load" error={error.message} onRetry={retry} back={["/", "Go to the home page"]} />;
  if (!data) return <Skeleton>Loading the projects…</Skeleton>;
  const built = [...data.projects, ...data.course].filter((p) => p.status === "solved").sort((a, b) => (b.solvedAt || "").localeCompare(a.solvedAt || ""));
  return (
    <>
      <PageHeader title="Projects">Whole programs, close to real work. Submit yours and hidden tests check it. Every project you finish goes into your portfolio with its code.</PageHeader>
      {!data.runner && <Notice tone="orange" role="alert" className="mb-6">Code can't run right now: the code runner is offline on this server. You can still read the projects and write your solution.</Notice>}

      <section aria-labelledby="real-h" className="mb-10">
        <h2 id="real-h" className="mb-4 text-xl">Real-world projects</h2>
        <ul className="card divide-y divide-line p-0">{data.projects.map((p) => <ProjectRow key={p.id} p={p} course={course} me={me} />)}</ul>
      </section>

      <section aria-labelledby="folio-h" className="mb-10">
        <div className="mb-4 flex items-baseline justify-between gap-3"><h2 id="folio-h" className="text-xl">Your portfolio</h2>{built.length > 0 && <span className="text-mute">{built.length} built</span>}</div>
        {built.length === 0 ? (
          <div className="card"><EmptyState as="h3" title="Your finished projects will be here" action={<Link to={`/projects/${data.projects[0].id}`} className="btn btn-primary">Open the first project</Link>}>Start with the folder tidier. It needs loops, functions and lists.</EmptyState></div>
        ) : <ul className="flex flex-col gap-3">{built.map((p) => <Built key={p.id} p={p} />)}</ul>}
      </section>

      {data.course.length > 0 && (
        <section aria-labelledby="mod-h">
          <h2 id="mod-h" className="text-xl">Course projects</h2>
          <p className="mt-1 mb-4 text-mute">One at the end of each course module. It opens when you've passed the module's lessons.</p>
          <ul className="grid grid-cols-1 gap-x-10 sm:grid-cols-2">
            {data.course.map((p) => (
              <li key={p.id} className="border-b border-line">
                {p.locked && p.status !== "solved"
                  ? <div className="flex min-h-14 items-center gap-3 py-2 text-mute"><Icon name="lock" size={18} className="shrink-0" /><span className="min-w-0 flex-1">{p.title}</span><span className="shrink-0 text-[15px]">Module {p.module}</span></div>
                  : <Link to={`/course/task/${p.id}`} className="flex min-h-14 items-center gap-3 py-2 hover:text-blue-ink"><StatusIcon status={p.status} size={20} /><span className="min-w-0 flex-1">{p.title}</span><span className="shrink-0 text-[15px] text-mute">Module {p.module}</span></Link>}
              </li>
            ))}
          </ul>
        </section>
      )}
    </>
  );
}

function Built({ p }) {
  const [open, setOpen] = useState(false);
  const copy = () => navigator.clipboard.writeText(p.code).then(() => toast("Code copied"), () => toast("The browser didn't allow copying", "red"));
  const save = () => {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([p.code], { type: "text/x-python" }));
    a.download = `${p.id.replace(/^pj-/, "")}.py`;
    a.click();
    URL.revokeObjectURL(a.href);
  };
  return (
    <li className="card">
      <div className="flex flex-wrap items-center gap-3">
        <StatusIcon status="solved" />
        <div className="min-w-0 flex-1">
          <h3 className="card-title">{p.title}</h3>
          <p className="text-[15px] text-mute">{p.solvedAt && <span>Finished {new Date(p.solvedAt).toLocaleDateString(locale)}</span>}</p>
        </div>
        {p.code && <button type="button" className="btn btn-white" aria-expanded={open} onClick={() => setOpen(!open)}>{open ? "Hide the code" : "Show the code"}</button>}
        <Link to={p.module ? `/course/task/${p.id}` : `/projects/${p.id}`} className="btn btn-ghost">Open</Link>
      </div>
      {open && (
        <div className="mt-4">
          <CodeView code={p.code.trimEnd()} numbers className="max-h-[420px] overflow-y-auto" />
          <div className="mt-3 flex flex-wrap gap-2"><button type="button" className="btn btn-white" onClick={copy}>Copy</button><button type="button" className="btn btn-white" onClick={save}>Save as a file</button></div>
        </div>
      )}
    </li>
  );
}
