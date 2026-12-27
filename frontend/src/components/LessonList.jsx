export default function LessonList({ stages, done, stats }) {
  return (
    <section className="band" id="lessons"><div className="wrap">
      <h2>Practical lessons</h2>
      <p className="lead">One hands-on lesson per stage: real code you run on your own computer in under an hour, with steps to follow and ideas to push further.</p>
      <ol className="llist">
        {stages.map((s) => {
          const ok = !!done[`${s.id}-L`];
          const n = stats?.lessonsDone?.[s.id] ?? 0;
          return (
            <li key={s.id}>
              <a href={`#${s.id}-lesson`}>
                <span className="ln">{s.name}</span>
                <b>{s.lesson.title}</b>
                <small>About {s.lesson.minutes} min{n > 0 && `, finished by ${n} ${n === 1 ? "learner" : "learners"}`}</small>
              </a>
              <i className={ok ? "ok" : ""}>{ok ? "Done" : "To do"}</i>
            </li>
          );
        })}
      </ol>
    </div></section>
  );
}
