import { useEffect, useState } from "react";
import { hasWebGL } from "../station/useQuality";

type Shots = typeof import("../station/scene/shots");

// A picture of a 3D model, or null while it is being made and "" when this
// browser can't make one.
export function useShot(key: string, take: (s: Shots) => Promise<string>, wanted = true) {
  const [url, setUrl] = useState<string | null>(hasWebGL ? null : "");
  useEffect(() => {
    if (!hasWebGL || !wanted) return;
    let live = true;
    import("../station/scene/shots").then(take).then((u) => { if (live) setUrl(u); }, () => { if (live) setUrl(""); });
    return () => { live = false; };
  }, [key, wanted]);
  return url;
}
