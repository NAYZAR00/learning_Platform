import { useMemo, useState } from "react";
import { api } from "../api.js";
import { Icon } from "../academy/icons.jsx";
import { EmptyState, ErrorState, PageHeader, Skeleton, useLoad } from "../academy/kit.jsx";
import { tr } from "../i18n/index.js";
import "../practice/missions.css";
import type { Me, UnitCourse } from "../station/types";
import { CourseCard } from "./CourseCard";
import { LEVELS, TOPICS, catalog, type PyFull, type Roadmap, type Status } from "./catalog";

interface Fine { q: string; topic: string; level: string; status: string }
const NONE: Fine = { q: "", topic: "all", level: "all", status: "all" };
const STATUS: Record<Status, string> = { new: "Not started", started: "In progress", done: "Finished" };

// Every course in one place, with search and filters.
export default function CoursesPage({ id, course, me }: { id: string; course: UnitCourse; me: Me }) {
  const [data, error, retry] = useLoad(() => Promise.all([api.pyCourse(id), api.roadmap(), api.learner(id)]), [id]) as [[PyFull, Roadmap, { done?: Record<string, unknown> }] | null, Error | null, () => void];
  const [f, setF] = useState(NONE);
  const items = useMemo(() => (data ? catalog(course, me, data[0], data[1], data[2].done || {}) : []), [data, course, me]);
  const needle = f.q.trim().toLowerCase();
  const shown = items.filter((c) => (f.topic === "all" || c.topic === f.topic) && (f.level === "all" || c.levels.some((l) => l === f.level)) && (f.status === "all" || c.status === f.status) &&
    (!needle || [c.title, c.text, ...c.words].some((w) => w.toLowerCase().includes(needle) || tr(w).toLowerCase().includes(needle))));
  if (error) return <ErrorState title="The courses didn't load" error={error.message} onRetry={retry} />;
  if (!data) return <Skeleton>Loading the courses…</Skeleton>;

  const filtered = f !== NONE && JSON.stringify({ ...f, q: needle }) !== JSON.stringify(NONE);
  const select = (label: string, key: "topic" | "level" | "status", options: [string, string][]) => (
    <label className={`min-w-0 ${key === "topic" ? "max-sm:col-span-2" : ""}`}><span className="sr-only">{label}</span>
      <select className="field w-full" value={f[key]} onChange={(e) => setF({ ...f, [key]: e.target.value })}>{options.map(([v, text]) => <option key={v} value={v}>{text}</option>)}</select>
    </label>
  );
  return (
    <>
      <PageHeader title="Courses">Short courses from the learning path, or Python in full depth with exams and certificates. All of them are written by Python Academy, and Pip can help in every lesson.</PageHeader>
      <div className="mb-6 grid grid-cols-2 gap-2 sm:grid-cols-3 lg:grid-cols-[minmax(0,1.6fr)_repeat(3,minmax(0,1fr))]" role="search" aria-label="Find a course">
        <label className="relative col-span-2 min-w-0 sm:col-span-3 lg:col-span-1">
          <span className="sr-only">Search courses</span>
          <Icon name="search" size={20} className="pointer-events-none absolute top-3 left-3 text-mute" />
          <input type="search" className="field w-full pl-10" value={f.q} onChange={(e) => setF({ ...f, q: e.target.value })} placeholder="Search courses and topics" maxLength={80} />
        </label>
        {select("Subject", "topic", [["all", "All subjects"], ...Object.entries(TOPICS)])}
        {select("Level", "level", [["all", "Any level"], ...LEVELS.map((l): [string, string] => [l, l])])}
        {select("Status", "status", [["all", "Any status"], ...Object.entries(STATUS)])}
      </div>
      <p className={filtered ? "mb-4 flex items-center gap-3 text-mute" : "sr-only"} role="status">
        <span>{shown.length === 1 ? "1 course" : `${shown.length} courses`}</span>
        {filtered && <button type="button" className="link" onClick={() => setF(NONE)}>Clear the filters</button>}
      </p>
      {shown.length > 0 ? <ul className="quest-grid">{shown.map((c) => <CourseCard key={c.id} c={c} />)}</ul>
        : <div className="card"><EmptyState mood="wow" title="No courses match" action={<button type="button" className="btn btn-white" onClick={() => setF(NONE)}>Clear the filters</button>}>Try fewer filters or another word.</EmptyState></div>}
    </>
  );
}
