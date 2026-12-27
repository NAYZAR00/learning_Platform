import { frac } from "../progress.js";

export default function Pace({ roadmap, me, isCore }) {
  const done = me.done || {};
  const max = Math.max(...roadmap.stages.map((s) => s.hours));
  const track = roadmap.tracks.find((t) => t.id === me.track)?.name.toLowerCase();
  return (
    <section className="band pace" id="pace"><div className="wrap">
      <h2>Weeks per stage at your pace</h2>
      <p className="lead">At {me.hoursPerWeek} hours a week, remaining work only. Grey stages are optional for the {track} track and are not counted in your finish date.</p>
      <div className="rows">
        {roadmap.stages.map((s) => {
          const c = isCore(s), left = s.hours * (1 - frac(s, done));
          return (
            <div key={s.id} className={`row${c ? "" : " opt"}`}>
              <span>{s.name}</span>
              <div className="tr"><i style={{ width: `${(left / max) * 100}%` }} /></div>
              <em>{Math.ceil(left / me.hoursPerWeek)} wk{c ? "" : " (opt.)"}</em>
            </div>
          );
        })}
      </div>
    </div></section>
  );
}
