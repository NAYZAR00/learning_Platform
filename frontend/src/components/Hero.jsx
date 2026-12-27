import { useEffect, useState } from "react";
import { summary } from "../progress.js";
import { Link } from "../router.jsx";
import { locale } from "../i18n/index.js";

export default function Hero({ roadmap, me, isCore, stats, onTrack, onHours, start }) {
  const { pct, weeks, end } = summary(roadmap.stages, me.done || {}, isCore, me.hoursPerWeek);
  const [hours, setHours] = useState(String(me.hoursPerWeek));

  // Save the hours a moment after typing stops, not on every keystroke.
  useEffect(() => {
    const v = Math.min(80, Math.max(1, parseInt(hours, 10) || 0));
    if (!v || v === me.hoursPerWeek) return;
    const t = setTimeout(() => onHours(v), 500);
    return () => clearTimeout(t);
  }, [hours]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <header id="top"><div className="wrap hero">
      <div>
        <h1>Go from Python basics to shipping AI products</h1>
        <p className="lead">Six stages, each with the topics to learn, the best free material, a hands-on lesson and one project to prove it. Your progress is saved on the server, so it is here when you come back.</p>
        <p className="cta"><Link className="startbtn" to={start}>Start the tutorials</Link><Link className="startbtn alt" to="/challenges">Coding challenges</Link></p>
        {stats && <p className="who"><b>{stats.learners}</b> {stats.learners === 1 ? "learner is" : "learners are"} following this roadmap.</p>}
      </div>
      <div className="stats">
        <div className="stat"><div className="big">{pct}%</div><div className="lbl">of your track done</div></div>
        <div className="stat"><div className="big">{weeks}</div><div className="lbl">
          {weeks ? `weeks to go, done around ${end.toLocaleDateString(locale, { month: "long", year: "numeric" })}` : "weeks to go: track complete"}
        </div></div>
      </div>
      <div className="ctrls">
        <div className="seg" role="group" aria-label="Track">
          {roadmap.tracks.map((t) => (
            <button key={t.id} id={`tr-${t.id}`} type="button" aria-pressed={me.track === t.id} onClick={() => onTrack(t.id)}>{t.name}</button>
          ))}
        </div>
        <label className="hpw" htmlFor="hpw">Hours a week
          <input id="hpw" type="number" min="1" max="80" value={hours} onChange={(e) => setHours(e.target.value)} />
        </label>
      </div>
    </div></header>
  );
}
