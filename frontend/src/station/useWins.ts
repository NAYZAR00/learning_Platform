import { useEffect, useRef, useState } from "react";
import type { Me } from "./types";
import type { Win } from "./Celebration";

interface Seen { xp: number; level: number; badges: string[]; levelShown?: boolean }

// Compares the learner with the last visit to the home page (kept in this
// browser), so achievements that no result screen has shown yet are celebrated here.
export function useWins(id: string, me: Me) {
  const key = `academy-seen:${id}`;
  const read = (): Seen | null => { try { return JSON.parse(localStorage.getItem(key) || "null"); } catch { return null; } };
  const [win, setWin] = useState<Win | null>(null);
  const old = useRef<Seen | null | undefined>(undefined);
  useEffect(() => {
    if (old.current === undefined) old.current = read();
    const badges = me.badges.filter((b) => b.earnedAt), was = old.current;
    if (was) {
      const fresh = badges.filter((b) => !was.badges.includes(b.id));
      const up = me.level > was.level && !was.levelShown;
      if (fresh.length || up) setWin({ badges: fresh.slice(0, 3), level: up ? me.level : null });
    }
    old.current = { xp: me.xp, level: me.level, badges: badges.map((b) => b.id) };
    try { localStorage.setItem(key, JSON.stringify(old.current)); } catch { /* storage is off: nothing to compare with next time */ }
  }, [me]);
  return { win, clear: () => setWin(null) };
}
