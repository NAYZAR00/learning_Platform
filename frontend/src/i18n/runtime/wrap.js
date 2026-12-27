import { Fragment } from "react";
import { lang, tr } from "../index.js";

const RAW = new Set(["code", "pre", "textarea", "script", "style"]); // code is never translated
const ATTRS = ["title", "aria-label", "placeholder", "alt"];
const isText = (c) => typeof c === "string" || typeof c === "number";

// Joins neighbouring pieces ("5", " of ", "8") so the whole phrase is
// translated at once. Positions are kept, so React matches children as before.
function children(list) {
  const out = list.slice();
  for (let i = 0; i < out.length; i++) {
    if (!isText(out[i])) continue;
    let text = "", j = i;
    for (; j < out.length && (isText(out[j]) || out[j] == null || typeof out[j] === "boolean"); j++) {
      if (isText(out[j])) text += out[j];
    }
    for (let k = i + 1; k < j; k++) out[k] = null;
    out[i] = tr(text);
    i = j - 1;
  }
  return out;
}

export function translateProps(type, props, many) {
  if (lang !== "my" || !props || props.translate === "no") return props;
  const host = typeof type === "string" || type === Fragment;
  // Components such as Link pass their children on in one array, so join their text here.
  if (!host && !many) return props;
  let next = props;
  const set = (k, v) => { if (v !== props[k]) { if (next === props) next = { ...props }; next[k] = v; } };
  if (host) for (const a of ATTRS) if (typeof props[a] === "string") set(a, tr(props[a]));
  if (!RAW.has(type)) {
    const c = props.children;
    if (typeof c === "string") set("children", tr(c));
    else if (many && Array.isArray(c) && c.some((x) => typeof x === "string")) set("children", children(c));
  }
  return next;
}
