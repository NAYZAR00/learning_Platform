import { useEffect, useState } from "react";
import type { Hearts } from "./MissionFrame";

// The hearts on screen. A wrong answer takes one (not in practice), and when
// they are gone the next one is fetched as soon as it is due.
export function useHearts(first: Hearts, free: boolean, lose: () => Promise<{ hearts: Hearts }>, look: () => Promise<{ hearts: Hearts }>) {
  const [hearts, setHearts] = useState(first);
  async function onWrong() {
    if (free) return;
    try { setHearts((await lose()).hearts); } catch (e) {
      const err = e as { status?: number; data?: { hearts?: Hearts } };
      if (err.status === 409) setHearts(err.data?.hearts ?? { ...hearts, count: 0 });
    }
  }
  const out = !free && hearts.count === 0;
  useEffect(() => {
    if (!out || !hearts.nextAt) return;
    const t = setTimeout(() => look().then((d) => setHearts(d.hearts)).catch(() => {}), Math.max(1000, new Date(hearts.nextAt).getTime() - Date.now() + 1500));
    return () => clearTimeout(t);
  }, [out, hearts]);
  return { hearts, onWrong, out };
}
