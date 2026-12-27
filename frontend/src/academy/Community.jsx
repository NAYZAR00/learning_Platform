import { api } from "../api.js";
import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { EmptyState, ErrorState, Notice, PageHeader, Skeleton, useLoad } from "./kit.jsx";
import { ANON } from "./Pages.jsx";
import { Avatar, fmt } from "./ui.jsx";

// Learning next to others: this week's XP, and solutions to read and vote on.
export default function Community({ id, me }) {
  return (
    <>
      <PageHeader title="Community">See who's learning this week, and how others solved the same challenge.</PageHeader>
      <div className="grid grid-cols-1 items-start gap-10 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)]">
        <Board id={id} me={me} />
        <Solutions id={id} />
      </div>
    </>
  );
}

function Board({ id, me }) {
  const [board, error, retry] = useLoad(() => api.xpLeaderboard(id), [id, me.xp]);
  return (
    <section aria-labelledby="board-h">
      <h2 id="board-h" className="text-xl">Weekly leaderboard</h2>
      <p className="mt-1 mb-4 text-mute">XP earned since Monday. Everyone starts again from zero each week.</p>
      {me.name === ANON && <Notice icon="user" className="mb-4">You appear as "Anonymous learner". <Link to="/settings" className="link">Choose a name</Link></Notice>}
      {error && <ErrorState error={error.message} onRetry={retry} />}
      {!board && !error && <Skeleton shape="list">Loading the leaderboard…</Skeleton>}
      {board?.top.length === 0 && (
        <div className="card">
          <EmptyState as="h3" mood="wow" title="Nobody has earned XP this week yet" action={<Link to="/path" className="btn btn-primary">Start a lesson</Link>}>Finish a lesson to take first place.</EmptyState>
        </div>
      )}
      {board?.top.length > 0 && (
        <ol className="card flex flex-col gap-1 p-2 sm:p-3">
          {board.top.map((r) => <Row key={r.position} r={r} />)}
          {board.me && board.me.position > board.top.length && <><li className="py-1 text-center text-mute" aria-hidden="true">⋯</li><Row r={board.me} /></>}
        </ol>
      )}
      {board && !board.me && board.top.length > 0 && <p className="mt-4 text-center text-mute">Earn XP this week to join the board.</p>}
    </section>
  );
}

function Row({ r }) {
  const medal = ["text-yellow", "text-locked-dark", "text-orange"][r.position - 1];
  return (
    <li className={`flex items-center gap-3 rounded-xl px-3 py-2.5 ${r.me ? "bg-blue-soft" : ""}`} aria-current={r.me ? "true" : undefined}>
      <span className="w-8 text-center font-semibold tabular-nums">
        {medal ? <Icon name="medal" size={26} className={`${medal} mx-auto`} title={`Place ${r.position}`} /> : r.position}
      </span>
      <Avatar name={r.nickname} size={44} me={r.me} />
      <span className="min-w-0 flex-1">
        <span className="block truncate font-medium">{r.nickname}{r.me && " (you)"}</span>
        <span className="block text-[15px] text-mute">Level {r.level}</span>
      </span>
      <span className="font-semibold tabular-nums">{fmt(r.weekXP)} XP</span>
    </li>
  );
}

// Classic challenges have shared solutions: solve one, then read and vote.
function Solutions({ id }) {
  const [list, error, retry] = useLoad(() => Promise.all([api.challenges(), api.learner(id)]).then(([all, l]) =>
    all.map((c) => ({ ...c, mine: !!l.solved?.[c.id] })).sort((a, b) => b.mine - a.mine || b.solvedBy - a.solvedBy || a.level - b.level).slice(0, 8)), [id]);
  return (
    <section aria-labelledby="sol-h">
      <h2 id="sol-h" className="text-xl">Shared solutions</h2>
      <p className="mt-1 mb-4 text-mute">Solve a classic challenge and you can read how others did it, and vote for the best.</p>
      {error ? <ErrorState error={error.message} onRetry={retry} /> : !list ? <Skeleton shape="list">Loading the challenges…</Skeleton> : (
        <>
          <ul className="divide-y divide-line border-y border-line">
            {list.map((c) => (
              <li key={c.id}>
                <Link to={`/challenges/${c.id}`} className="flex min-h-14 items-center gap-3 py-2 hover:text-blue-ink">
                  <Icon name={c.mine ? "check" : "code"} size={20} className={`shrink-0 ${c.mine ? "text-green" : "text-mute"}`} />
                  <span className="min-w-0 flex-1"><span className="block">{c.title}</span><span className="block text-sm text-mute">{c.solvedBy === 0 ? "Nobody has solved it yet" : c.solvedBy === 1 ? "1 learner solved it" : `${c.solvedBy} learners solved it`}</span></span>
                  <span className="shrink-0 text-[15px] text-blue-ink">{c.mine ? "Read solutions" : "Solve it"}</span>
                </Link>
              </li>
            ))}
          </ul>
          <Link to="/challenges" className="btn btn-white mt-4">All classic challenges</Link>
        </>
      )}
    </section>
  );
}
