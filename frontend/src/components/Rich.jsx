// Text with `backticks` becomes text with <code>.
import { tr } from "../i18n/index.js";

export function Rich({ text }) {
  return tr(text).split("`").map((part, i) => (i % 2 ? <code key={i}>{part}</code> : part));
}
