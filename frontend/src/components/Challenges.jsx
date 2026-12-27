import { useEffect, useState } from "react";
import { api } from "../api.js";
import { Link } from "../router.jsx";
import TopBar from "./TopBar.jsx";
import { tr } from "../i18n/index.js";
import { ErrorState, Skeleton } from "../academy/kit.jsx";

export const LEVELS = { 1: "Easy", 2: "Medium", 3: "Hard", 4: "Expert" };

export function LevelBadge({ level, points }) {
  return <span className={`lvl lvl${level}`}>{LEVELS[level]}{points ? `, ${points} points` : ""}</span>;
}

export default function Challenges({ id, me, roadmap, onNickname }) {
  const [list, setList] = useState(null);
  const [board, setBoard] = useState(null);
  const [stage, setStage] = useState("all");
  const [level, setLevel] = useState("all");
  const [status, setStatus] = useState("all");
  const [error, setError] = useState("");

  const load = () => {
    setError("");
    Promise.all([api.challenges(), api.leaderboard(id)])
      .then(([c, b]) => { setList(c); setBoard(b); })
      .catch((e) => setError(e.message));
  };
  useEffect(() => {
    document.title = tr("Classic challenges");
    load();
    return () => { document.title = "Python Academy"; };
  }, [id, me.nickname, me.points]);

  const stageName = Object.fromEntries(roadmap.stages.map((s) => [s.id, s.name]));
  const solved = me.solved || {};
  const shown = (list || []).filter((c) =>
    (stage === "all" || c.stage === stage) &&
    (level === "all" || String(c.level) === level) &&
    (status === "all" || (status === "solved") === !!solved[c.id]));

  return (
    <div className="chal">
      <TopBar active="challenges" />
      <header className="band chead"><div className="wrap chero">
        <div>
          <h1>Classic challenges</h1>
          <p className="lead">Write a function, then press Attempt to run it against hidden tests. Each solve earns points, raises your rank and unlocks everyone else's solutions to compare with yours.</p>
        </div>
        <Profile me={me} total={list?.length} onNickname={onNickname} />
      </div></header>

      <div className="band cbody"><div className="wrap cgrid">
        <section>
          <div className="filters">
            <Seg label="Stage" value={stage} set={setStage} options={[["all", "All stages"], ...roadmap.stages.map((s) => [s.id, s.name])]} />
            <Seg label="Level" value={level} set={setLevel} options={[["all", "All levels"], ...Object.entries(LEVELS)]} />
            <Seg label="Status" value={status} set={setStatus} options={[["all", "All"], ["todo", "To do"], ["solved", "Solved"]]} />
          </div>
          {error && <ErrorState error={error} onRetry={load} />}
          {!list && !error && <Skeleton shape="list">Loading challenges…</Skeleton>}
          {list && <ul className="clist">
            {shown.map((c) => (
              <li key={c.id} className={solved[c.id] ? "done" : ""}>
                <Link to={`/challenges/${c.id}`}>
                  <div>
                    <LevelBadge level={c.level} points={c.points} />
                    <b>{c.title}</b>
                    <small>{stageName[c.stage]}{c.solvedBy > 0 && `, solved by ${c.solvedBy} ${c.solvedBy === 1 ? "learner" : "learners"}`}</small>
                  </div>
                  <span className="cstate">{solved[c.id] ? "Solved" : "Start"}</span>
                </Link>
              </li>
            ))}
            {list && shown.length === 0 && <li className="muted">No challenges match these filters. <button type="button" className="link" onClick={() => { setStage("all"); setLevel("all"); setStatus("all"); }}>Clear the filters</button></li>}
          </ul>}
        </section>
        <Leaderboard board={board} />
      </div></div>
    </div>
  );
}

function Seg({ label, value, set, options }) {
  return (
    <div className="fseg" role="group" aria-label={label}>
      {options.map(([v, t]) => (
        <button key={v} type="button" aria-pressed={value === v} onClick={() => set(v)}>{t}</button>
      ))}
    </div>
  );
}

function Profile({ me, total, onNickname }) {
  const [name, setName] = useState(me.nickname || "");
  const [msg, setMsg] = useState("");
  useEffect(() => setName(me.nickname || ""), [me.nickname]);
  const prevMin = [0, 4, 16, 36, 70, 120].filter((m) => m <= me.points).pop() ?? 0;
  const pct = me.nextRank ? ((me.points - prevMin) / (me.nextRank - prevMin)) * 100 : 100;

  const save = async (e) => {
    e.preventDefault();
    setMsg(await onNickname(name.trim()) ? "Saved" : "");
  };

  return (
    <div className="profile">
      <div className="prow">
        <div><div className="big">{me.points}</div><div className="lbl">points</div></div>
        <div><div className="prank">{me.rank}</div><div className="lbl">{me.nextRank ? `${me.nextRank - me.points} points to the next rank` : "Top rank reached"}</div></div>
        <div><div className="prank">{Object.keys(me.solved || {}).length}{total ? ` / ${total}` : ""}</div><div className="lbl">solved</div></div>
      </div>
      <div className="pbar"><i style={{ width: `${pct}%` }} /></div>
      <form className="nick" onSubmit={save}>
        <label htmlFor="nick">Leaderboard name</label>
        <div>
          <input id="nick" value={name} maxLength={24} placeholder="Anonymous learner" onChange={(e) => { setName(e.target.value); setMsg(""); }} />
          <button type="submit" className="btn">Save</button>
        </div>
        {msg && <small role="status">{msg}</small>}
      </form>
    </div>
  );
}

function Leaderboard({ board }) {
  return (
    <aside className="board" id="leaderboard">
      <h2>Leaderboard</h2>
      {!board ? <p className="muted">Loading…</p> : board.top.length === 0
        ? <p className="muted">No one has solved a challenge yet. Be the first.</p>
        : (
          <ol>
            {board.top.map((r) => <Row key={r.position} r={r} />)}
            {board.me && board.me.position > board.top.length && <>
              <li className="gap">…</li>
              <Row r={board.me} />
            </>}
          </ol>
        )}
      {board && !board.me && board.top.length > 0 && <p className="muted small">Solve a challenge to join the board.</p>}
    </aside>
  );
}

function Row({ r }) {
  return (
    <li className={r.me ? "me" : ""}>
      <span className="pos">{r.position}</span>
      <span className="bwho"><b>{r.nickname}{r.me ? " (you)" : ""}</b><small>{r.rank}, {r.solved} solved</small></span>
      <span className="pts">{r.points}</span>
    </li>
  );
}
