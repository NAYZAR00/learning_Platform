// Two languages: English (the source text) and Myanmar.
//
// The pages are written in English. In Myanmar mode, runtime/ (our wrapper
// around React's JSX) passes each piece of text through tr(), which looks it
// up in my/*.txt. Anything without a translation stays in English.
//
// Dictionary lines are `English ⇒ Myanmar`. `#1` stands for a number and `$1`
// for any text (translated too if it is in the dictionary). `\n` is a new line and
// `⧵` a backslash, so a `\n` shown to the reader is written `⧵n`.
const KEY = "academy-lang";

export const LANGS = [
  { id: "en", label: "English" },
  { id: "my", label: "မြန်မာ" },
];

function pick() {
  let saved = null;
  try { saved = localStorage.getItem(KEY); } catch {}
  if (saved === "en" || saved === "my") return saved;
  return navigator.language?.toLowerCase().startsWith("my") ? "my" : "en";
}

export const lang = pick();
// For dates. Digits stay 0-9, to match the numbers in the lessons and code.
export const locale = lang === "my" ? "my-MM-u-nu-latn" : undefined;

export function setLang(id) {
  try { localStorage.setItem(KEY, id); } catch {}
  location.reload();
}

const exact = new Map();
let patterns = []; // [{ re, names, to, weight }]
const cache = new Map();
const files = import.meta.glob("./my/*.txt", { query: "?raw", import: "default" });
// my/course-NN.txt holds one course module. They are large, so each is loaded
// with the first page of its module rather than at the start.
const isModule = /course-\d+\.txt$/;
const modules = new Map(); // "01" -> promise

const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

const unesc = (s) => s.trim().replace(/\\n/g, "\n").replace(/⧵/g, "\\");

export function addDictionary(text) {
  for (const line of text.split("\n")) {
    const at = line.indexOf(" ⇒ ");
    if (at < 0) continue; // a `// comment` or an empty line
    const from = unesc(line.slice(0, at)), to = unesc(line.slice(at + 3));
    exact.set(from, to); // also with slots: a lesson can show a real "#1"
    if (!/[#$]\d/.test(from)) continue;
    const names = [];
    const re = from.split(/([#$]\d)/).map((p) => {
      if (!/^[#$]\d$/.test(p)) return esc(p);
      names.push(p);
      return p[0] === "#" ? "([\\d.,–]+)" : "(.+?)";
    }).join("");
    patterns.push({ re: new RegExp(`^${re}$`, "s"), names, to, weight: from.replace(/[#$]\d/g, "").length });
  }
  patterns.sort((a, b) => b.weight - a.weight); // the most specific first
}

// Call before the first render.
export async function loadLanguage() {
  document.documentElement.lang = lang;
  if (lang !== "my") return;
  const font = document.createElement("link");
  font.rel = "stylesheet";
  font.href = "https://fonts.googleapis.com/css2?family=Noto+Sans+Myanmar:wght@400..700&display=swap";
  document.head.append(font);
  const start = Object.keys(files).filter((path) => !isModule.test(path));
  const all = await Promise.all(start.map((path) => files[path]()));
  all.forEach(addDictionary);
  // Text written on the admin pages. Without it, those parts stay in English.
  await fetch("/api/translations").then((r) => r.json()).then((d) => addTexts(d.texts)).catch(() => {});
}

export function addTexts(texts) {
  for (const [en, my] of Object.entries(texts || {})) exact.set(en, my);
  cache.clear();
}

// Which of these texts have no Myanmar yet. Reads every dictionary, also while
// the page is in English; tr() only uses them in Myanmar.
let everything = null;
export async function missingTexts(texts) {
  everything ??= Promise.all([...Object.keys(files).map((path) => files[path]().then(addDictionary)), fetch("/api/translations").then((r) => r.json()).then((d) => addTexts(d.texts))])
    .then(() => cache.clear()).catch((e) => { everything = null; throw e; });
  await everything;
  const known = (s) => exact.has(s) || !/[A-Za-z]{2}/.test(s);
  return texts.filter((s) => !known(s) && !s.split(/```[\s\S]*?```|\n{2,}/).every((p) => known(p.trim())) && find(s) === s);
}

// Adds the text of a course module ("01"). If it can't be loaded, the module
// stays in English and the next page tries again.
export function loadModule(number) {
  const load = files[`./my/course-${number}.txt`];
  if (lang !== "my" || !load) return Promise.resolve();
  if (!modules.has(number)) {
    modules.set(number, load().then((text) => { addDictionary(text); cache.clear(); })
      .catch(() => { modules.delete(number); }));
  }
  return modules.get(number);
}

function find(s) {
  if (exact.has(s)) return exact.get(s);
  if (s.length < 400) {
    const parts = s.includes("· "); // "2 weeks · Loops" is split below, not matched by a bare "#1 $1"
    for (const p of patterns) {
      if (parts && p.weight < 2) continue;
      const m = p.re.exec(s);
      if (m) return p.to.replace(/[#$]\d/g, (name) => {
        const v = m[p.names.indexOf(name) + 1];
        return name[0] === "$" ? tr(v) : v;
      });
    }
    // "A · B": translate each part.
    if (parts) return s.split(/(\s*· )/).map((p) => (p.includes("· ") ? p : tr(p))).join("");
    // "A, B" or "A: B": the same, but only when every part is in the dictionary.
    const list = s.split(/(, |: )/);
    if (list.length > 1) {
      const to = list.map((p, i) => (i % 2 || !/[A-Za-z]/.test(p) ? p : tr(p)));
      if (to.every((p, i) => i % 2 || p !== list[i] || !/[A-Za-z]/.test(p))) return to.join("");
    }
  }
  return s;
}

export function tr(s) {
  if (lang !== "my" || typeof s !== "string" || !/[A-Za-z]/.test(s)) return s;
  let out = cache.get(s);
  if (out === undefined) {
    const [, before, core, after] = /^(\s*)([\s\S]*?)(\s*)$/.exec(s);
    out = before + find(core) + after;
    if (cache.size > 5000) cache.clear();
    cache.set(s, out);
  }
  return out;
}

// True when lesson text is still only in English.
export const untranslated = (s) => lang === "my" && !!s && tr(s) === s;
