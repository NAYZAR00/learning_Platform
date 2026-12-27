import { api } from "../api.js";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { ErrorState, Notice, PageHeader, Skeleton, useLoad } from "./kit.jsx";
import { BadgeIcon, Bar, Ring, StatTile } from "./ui.jsx";
import { DIFF, DifficultyBadge } from "../practice/DifficultyBadge.jsx";
import { locale } from "../i18n/index.js";

// ---------- Shared bits ----------

export { DIFF, DifficultyBadge };

export const TOPIC_ICON = {
  fundamentals: "sprout", types: "book", conditionals: "path", loops: "target", collections: "map", functions: "code",
  oop: "medal", algorithms: "trophy", math: "star", data: "bolt", ml: "brain", ai: "sparkle",
};

export function StatusIcon({ status, size = 28 }) {
  if (status === "solved")
    return <span className="grid shrink-0 place-items-center rounded-full bg-green text-on-color" style={{ width: size, height: size }} title="Solved"><Icon name="check" size={size * 0.6} strokeWidth={2.6} /><span className="sr-only">Solved</span></span>;
  if (status === "attempted")
    return <span className="grid shrink-0 place-items-center rounded-full border-2 border-orange bg-orange-soft" style={{ width: size, height: size }} title="Attempted"><span className="sr-only">Attempted</span></span>;
  return <span className="shrink-0 rounded-full border-2 border-locked-dark" style={{ width: size, height: size }} title="Not started"><span className="sr-only">Not started</span></span>;
}

export const duration = (s) => (s == null ? "–" : s < 60 ? `${s}s` : s < 3600 ? `${Math.floor(s / 60)}m ${String(s % 60).padStart(2, "0")}s` : `${Math.floor(s / 3600)}h ${String(Math.floor((s % 3600) / 60)).padStart(2, "0")}m`);
const pct = (x) => `${Math.round(x * 100)}%`;

// This week's coding goals.
export function WeeklyMissions({ missions }) {
  return (
    <section className="card" aria-labelledby="missions-h">
      <div className="flex items-baseline justify-between gap-3">
        <h2 id="missions-h" className="card-title">Weekly coding missions</h2>
        <span className="text-[15px] text-mute">New ones on Monday</span>
      </div>
      <ul className="mt-4 flex flex-col gap-4">
        {missions.map((m) => (
          <li key={m.id} className="flex items-center gap-3">
            <Icon name={m.done ? "check" : "target"} size={22} className={`shrink-0 ${m.done ? "text-green" : "text-mute"}`} />
            <div className="min-w-0 flex-1">
              <p className="flex justify-between gap-2"><span>{m.title}</span><span className="shrink-0 text-yellow-ink">+{m.xp} XP</span></p>
              <Bar value={m.progress} max={m.target} color={m.done ? "bg-green" : "bg-yellow"} label={`${m.title}: ${m.progress} of ${m.target}`} className="mt-1.5" />
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}

export const Offline = () => (
  <Notice tone="orange" role="alert" className="mb-6">Code can't run right now: the code runner is offline on this server. You can still read the challenges and write your solution.</Notice>
);

// ---------- Coding progress ----------

export function PracticeProgress({ id, me }) {
  const [data, error, retry] = useLoad(() => api.practice(id), [id]);
  if (error) return <ErrorState error={error.message} onRetry={retry} />;
  if (!data) return <Skeleton>Loading your progress…</Skeleton>;
  const { stats } = data;
  const title = (cid) => data.challenges.find((c) => c.id === cid)?.title || cid;
  const firstOpen = (topic) => data.challenges.find((c) => c.category === topic && stats.statuses[c.id]?.status !== "solved");
  const codeBadges = me.badges.filter((b) => b.id.startsWith("code-") || b.id === "challenger");

  const tiles = [
    ["check", "text-green", `${stats.solved.total || 0}/${stats.available.total}`, "Problems solved"],
    ["target", "text-blue", stats.submits ? pct(stats.successRate) : "None yet", stats.submits ? `Success rate (${stats.passed}/${stats.submits} submits)` : "Submitted solutions"],
    ["flame", "text-orange", `${stats.streak} day${stats.streak === 1 ? "" : "s"}`, "Current coding streak"],
    ["calendar", "text-red", stats.avgSeconds == null ? "No time yet" : duration(stats.avgSeconds), "Average time to solve"],
  ];

  return (
    <>
      <PageHeader title="My coding progress" crumbs={[["/practice", "Practice Missions"], [null, "My progress"]]} />

      <section className="mb-4 grid grid-cols-2 gap-4 lg:grid-cols-4" aria-label="Totals">
        {tiles.map(([icon, cls, v, label]) => (
          <StatTile key={label} icon={icon} iconClass={cls} value={v} label={label} />
        ))}
      </section>

      <div className="mb-4 grid grid-cols-1 gap-4 lg:grid-cols-2">
        <section className="card" aria-labelledby="diff-h">
          <h2 id="diff-h" className="card-title mb-4">By difficulty</h2>
          {["easy", "medium", "hard"].map((d) => (
            <div key={d} className="mb-3.5 last:mb-0">
              <div className="mb-1.5 flex justify-between font-semibold"><span>{DIFF[d].label}</span><span className="text-mute">{stats.solved[d] || 0} of {stats.available[d]}</span></div>
              <Bar value={stats.solved[d] || 0} max={stats.available[d]} color={DIFF[d].bar} label={`Solved: ${DIFF[d].label}`} />
            </div>
          ))}
        </section>
        <section className="card" aria-labelledby="weak-h">
          <h2 id="weak-h" className="card-title">Topics to work on</h2>
          {stats.weak.length === 0 ? (
            <p className="mt-3 font-normal text-mute">{stats.submits ? "No weak spots yet. Keep going!" : "Submit a few solutions and Pip will spot the topics that need more practice."}</p>
          ) : (
            <ul className="mt-3 flex flex-col gap-3">
              {stats.weak.map((t) => {
                const c = firstOpen(t.id);
                return (
                  <li key={t.id} className="flex items-center gap-3 rounded-xl bg-red-soft p-3">
                    <Icon name={TOPIC_ICON[t.id]} size={24} className="text-red-ink" />
                    <div className="min-w-0 flex-1"><div className="font-semibold">{t.title}</div><div className="text-sm font-medium text-red-ink">{t.reason}</div></div>
                    {c && <Link to={`/practice/c/${c.id}`} className="btn btn-white min-h-10 px-3 text-sm">Practise</Link>}
                  </li>
                );
              })}
            </ul>
          )}
        </section>
      </div>

      <section className="card mb-4" aria-labelledby="topics-h">
        <h2 id="topics-h" className="card-title mb-4">Topics</h2>
        <ul className="grid grid-cols-1 gap-x-6 gap-y-4 sm:grid-cols-2">
          {stats.topics.map((t) => (
            <li key={t.id} className="flex items-center gap-3">
              <Icon name={TOPIC_ICON[t.id]} size={22} className="shrink-0 text-primary" />
              <div className="min-w-0 flex-1">
                <div className="flex justify-between gap-2 text-[15px] font-semibold">
                  <span className="truncate">{t.title}</span>
                  <span className="shrink-0 text-mute">{t.solved}/{t.total}{t.submits > 0 && ` (${pct(t.successRate)})`}</span>
                </div>
                <Bar value={t.solved} max={t.total} color={t.weak ? "bg-red" : "bg-green"} label={`${t.title}: ${t.solved} of ${t.total} solved`} className="mt-1.5 !h-2.5" />
              </div>
            </li>
          ))}
        </ul>
      </section>

      <div className="mb-4 grid grid-cols-1 gap-4 lg:grid-cols-2">
        <section className="card" aria-labelledby="best-h">
          <h2 id="best-h" className="card-title">Personal bests</h2>
          {stats.records.length === 0 ? <p className="mt-3 font-normal text-mute">Solve a challenge to set your first record.</p> : (
            <dl className="mt-3 flex flex-col gap-2.5">
              {stats.records.map((r) => (
                <div key={r.label} className="flex items-center justify-between gap-3 rounded-xl bg-page px-4 py-3">
                  <dt className="font-medium text-mute">{r.label}{r.challengeId && <>: <Link to={`/practice/c/${r.challengeId}`} className="text-blue-ink">{title(r.challengeId)}</Link></>}</dt>
                  <dd className="shrink-0 font-bold">{r.value}</dd>
                </div>
              ))}
            </dl>
          )}
        </section>
        <WeeklyMissions missions={stats.missions} />
      </div>

      <section className="card mb-4" aria-labelledby="act-h">
        <h2 id="act-h" className="card-title">Coding activity</h2>
        <p className="text-sm font-normal text-mute">Passing submissions per day, last 12 weeks. Longest streak: {stats.longestStreak} day{stats.longestStreak === 1 ? "" : "s"}.</p>
        <Heatmap activity={stats.activity} />
      </section>

      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        <section className="card" aria-labelledby="recent-h">
          <h2 id="recent-h" className="card-title">Recent submissions</h2>
          {stats.recent.length === 0 ? <p className="mt-3 font-normal text-mute">Nothing submitted yet.</p> : (
            <ul className="mt-3 flex flex-col">
              {stats.recent.map((s) => (
                <li key={s.id}>
                  <Link to={`/practice/c/${s.challengeId}`} className="flex items-center gap-3 rounded-lg px-2 py-2 hover:bg-page">
                    <Icon name={s.ok ? "check" : "x"} size={20} strokeWidth={2.6} className={s.ok ? "text-green" : "text-red"} />
                    <span className="min-w-0 flex-1 truncate font-medium">{title(s.challengeId)}</span>
                    <span className="text-sm font-medium text-mute">{s.passed}/{s.total}, {ago(s.at)}</span>
                  </Link>
                </li>
              ))}
            </ul>
          )}
        </section>
        <section className="card" aria-labelledby="cbadges-h">
          <h2 id="cbadges-h" className="card-title">Coding badges</h2>
          <ul className="mt-3 grid grid-cols-3 gap-3 sm:grid-cols-4">
            {codeBadges.map((b) => (
              <li key={b.id} className="flex flex-col items-center gap-1.5 text-center" title={b.description}>
                <BadgeIcon badge={b} size={56} />
                <span className={`text-xs font-semibold ${b.earnedAt ? "" : "text-mute"}`}>{b.title}</span>
              </li>
            ))}
          </ul>
        </section>
      </div>
    </>
  );
}

export function ago(at) {
  const s = Math.max(0, (Date.now() - new Date(at).getTime()) / 1000);
  if (s < 60) return "just now";
  if (s < 3600) return `${Math.floor(s / 60)} min ago`;
  if (s < 86400) return `${Math.floor(s / 3600)} h ago`;
  return new Date(at).toLocaleDateString(locale, { day: "numeric", month: "short" });
}

function Heatmap({ activity }) {
  // Columns are weeks (Monday on top), the last 12 weeks up to today.
  const today = new Date();
  const start = new Date(today);
  start.setDate(today.getDate() - ((today.getDay() + 6) % 7) - 77);
  const days = [];
  for (const d = new Date(start); d <= today; d.setDate(d.getDate() + 1)) days.push(new Date(d));
  const key = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  const shade = (n) => (!n ? "bg-locked" : n === 1 ? "bg-green/40" : n < 4 ? "bg-green/70" : "bg-green");
  const total = Object.values(activity).reduce((a, b) => a + b, 0);
  return (
    <div className="mt-3 overflow-x-auto">
      <div className="grid w-max grid-flow-col grid-rows-7 gap-1" role="img" aria-label={`${total} passing submissions in the last 12 weeks`}>
        {days.map((d) => <span key={key(d)} className={`size-3.5 rounded-[4px] ${shade(activity[key(d)])}`} title={`${key(d)}: ${activity[key(d)] || 0}`} />)}
      </div>
    </div>
  );
}
