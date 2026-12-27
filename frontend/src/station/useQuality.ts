import { useEffect, useState } from "react";

// Checked once: some browsers and virtual machines have no WebGL.
export const hasWebGL = (() => { try { return !!document.createElement("canvas").getContext("webgl2"); } catch { return false; } })();

export type Quality = "high" | "low";

// Phones and small screens get a lighter scene. ?quality=low|high overrides it.
export function useQuality(): { quality: Quality; still: boolean } {
  const read = () => {
    const forced = new URLSearchParams(location.search).get("quality");
    const small = matchMedia("(max-width: 1023px), (pointer: coarse)").matches;
    return {
      quality: (forced === "low" || forced === "high" ? forced : small ? "low" : "high") as Quality,
      still: matchMedia("(prefers-reduced-motion: reduce)").matches,
    };
  };
  const [q, setQ] = useState(read);
  useEffect(() => {
    const update = () => setQ((old) => { const n = read(); return n.quality === old.quality && n.still === old.still ? old : n; });
    addEventListener("resize", update);
    return () => removeEventListener("resize", update);
  }, []);
  return q;
}
