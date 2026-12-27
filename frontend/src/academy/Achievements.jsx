import { Link } from "../router.jsx";
import { Icon } from "./icons.jsx";
import { PageHeader } from "./kit.jsx";
import MissionsCard from "./Missions.jsx";
import { StreakCard } from "./Shell.jsx";
import { WORDS } from "./Help.jsx";
import { BadgeIcon, Ring, fmt } from "./ui.jsx";
import { locale } from "../i18n/index.js";

// Level, missions and badges: what has been reached, and what comes next.
export default function Achievements({ me }) {
  const earned = me.badges.filter((b) => b.earnedAt).sort((a, b) => b.earnedAt.localeCompare(a.earnedAt));
  const ahead = me.badges.filter((b) => !b.earnedAt);
  return (
    <>
      <PageHeader title="Achievements">Everything you've reached, and what you can reach next.</PageHeader>
      <div className="mb-10 grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
        <section className="card flex items-center gap-5" aria-labelledby="lvl-h">
          <Ring value={me.xp - me.levelStart} max={me.levelNext - me.levelStart} size={104} stroke={9} color="var(--color-primary)" label="Progress to the next level"><span className="text-3xl font-semibold">{me.level}</span></Ring>
          <div>
            <h2 id="lvl-h" className="card-title">Level {me.level}</h2>
            <p>{fmt(me.xp)} XP</p><p className="text-[15px] text-mute">{fmt(me.levelNext - me.xp)} XP to level {me.level + 1}</p>
          </div>
        </section>
        <StreakCard me={me} />
        <div className="*:h-full md:col-span-2 lg:col-span-1"><MissionsCard me={me} /></div>
      </div>

      <section aria-labelledby="got-h" className="mb-10">
        <h2 id="got-h" className="mb-5 text-xl">Badges you've earned</h2>
        {earned.length === 0 ? <p className="text-mute">None yet. Your first lesson earns you one. <Link to={me.current ? `/lesson/${me.current}` : "/path"} className="link">Start it now</Link></p> : (
          <ul className="grid grid-cols-2 gap-x-4 gap-y-7 sm:grid-cols-3 lg:grid-cols-5">
            {earned.map((b) => (
              <li key={b.id} className="flex flex-col items-center gap-1 text-center">
                <BadgeIcon badge={b} size={72} />
                <span className="mt-1 leading-tight font-medium">{b.title}</span>
                <span className="text-sm text-mute">Earned {new Date(b.earnedAt).toLocaleDateString(locale)}</span>
              </li>
            ))}
          </ul>
        )}
      </section>

      {ahead.length > 0 && (
        <section aria-labelledby="next-h" className="mb-10">
          <h2 id="next-h" className="mb-4 text-xl">Still to earn</h2>
          <ul className="grid grid-cols-1 gap-x-10 sm:grid-cols-2">
            {ahead.map((b) => (
              <li key={b.id} className="flex items-center gap-4 border-b border-line py-3">
                <BadgeIcon badge={b} size={44} />
                <span className="min-w-0"><span className="block font-medium">{b.title}</span><span className="block text-[15px] text-mute">{b.description}</span></span>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section aria-labelledby="how-h">
        <h2 id="how-h" className="mb-4 text-xl">How rewards work</h2>
        <dl className="grid grid-cols-1 gap-x-10 gap-y-5 sm:grid-cols-2">
          {WORDS.map(([icon, cls, title, text]) => (
            <div key={title} className="flex gap-3"><Icon name={icon} size={22} className={`mt-0.5 shrink-0 ${cls}`} /><div><dt className="font-semibold">{title}</dt><dd className="text-mute">{text}</dd></div></div>
          ))}
        </dl>
      </section>
    </>
  );
}
