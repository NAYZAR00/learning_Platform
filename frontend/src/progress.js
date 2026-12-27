// Share of a stage's topics that are ticked (0..1).
export const frac = (s, done) =>
  s.topics.filter((_, i) => done[`${s.id}-${i}`]).length / s.topics.length;

// Hours left on the stages that are core for the learner's track.
export function summary(stages, done, isCore, hpw) {
  let total = 0, left = 0;
  for (const s of stages) {
    if (!isCore(s)) continue;
    total += s.hours;
    left += s.hours * (1 - frac(s, done));
  }
  const weeks = Math.ceil(left / hpw);
  const end = new Date();
  end.setDate(end.getDate() + weeks * 7);
  return { pct: total ? Math.round(100 * (1 - left / total)) : 0, weeks, end };
}
