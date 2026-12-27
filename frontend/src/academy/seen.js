import { useEffect } from "react";

// A result screen has just shown these achievements, so the home page doesn't
// need to announce them again (see station/useWins.ts).
export function useAnnounced(earned) {
  useEffect(() => {
    if (!earned?.badges?.length && !earned?.levelUp) return;
    try {
      const key = `academy-seen:${localStorage.getItem("ai-roadmap-learner")}`;
      const seen = JSON.parse(localStorage.getItem(key) || "null");
      if (!seen) return;
      const badges = [...new Set([...seen.badges, ...(earned.badges || []).map((b) => b.id)])];
      localStorage.setItem(key, JSON.stringify({ ...seen, badges, levelShown: seen.levelShown || !!earned.levelUp }));
    } catch { /* storage is off: the home page has nothing to compare with either */ }
  }, [earned]);
}
