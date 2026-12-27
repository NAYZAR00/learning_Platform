import { useState } from "react";
import { runPython } from "../python.js";
import { CodeView, highlight, inline } from "./code.jsx";
import { tr } from "../i18n/index.js";

// Every exercise is controlled: the lesson keeps its `value`, and grade()
// says whether that value is right. `item.perm` holds the shuffles, made
// once per question so they don't change between renders.

export const TYPE_LABEL = {
  choice: "Choose the answer",
  output: "Predict the output",
  blanks: "Fill in the blanks",
  arrange: "Arrange the code",
  error: "Find the error",
  match: "Match the pairs",
  write: "Write the code",
};

const shuffle = (n) => {
  const a = [...Array(n).keys()];
  for (let i = n - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
};

// Shuffles for one question. Never leaves an arrange puzzle already solved.
export function prepare(ex) {
  switch (ex.type) {
    case "choice": case "output": return { options: shuffle(ex.options.length) };
    case "blanks": return { bank: shuffle(ex.bank.length) };
    case "arrange": {
      const n = ex.lines.length + (ex.distractors?.length || 0);
      let p = shuffle(n);
      for (let t = 0; t < 5 && p.slice(0, ex.lines.length).every((v, i) => v === i); t++) p = shuffle(n);
      return { pieces: p };
    }
    case "match": return ex.right ? {} : { left: shuffle(ex.pairs.length), right: shuffle(ex.pairs.length) };
    default: return {};
  }
}

export function initialValue(ex) {
  switch (ex.type) {
    case "blanks": return ex.answers.map(() => null);
    case "arrange": return [];
    case "match": return ex.right ? ex.left.map(() => null) : { matched: [], mistakes: 0 };
    case "write": return { code: ex.starter || "", results: null, output: "" };
    default: return null;
  }
}

export function isAnswered(ex, v) {
  switch (ex.type) {
    case "blanks": return v.every((x) => x !== null);
    case "arrange": return v.length > 0;
    case "match": return ex.right ? v.every((x) => x !== null) : v.matched.length === ex.pairs.length;
    case "write": return v.code.trim() !== "";
    default: return v !== null;
  }
}

function runForOutput(code) {
  return new Promise((resolve) => {
    let out = "", failed = false;
    runPython(code, [], (ev) => {
      if (ev.type === "out") out += ev.text;
      if (ev.type === "err" || ev.type === "error") failed = true;
      if (ev.type === "done" || ev.type === "error") resolve({ out: out.trim(), failed });
    });
  });
}

function runTests(code, tests, onStatus) {
  return new Promise((resolve) => {
    let results = null, out = "", error = "";
    runPython(code, [], (ev) => {
      if (ev.type === "status") onStatus?.(ev.text);
      if (ev.type === "out") out += ev.text;
      if (ev.type === "results") results = JSON.parse(ev.text);
      if (ev.type === "error") error = ev.text.trim().split("\n").filter(Boolean).slice(-1)[0] || ev.text;
      if (ev.type === "done" || ev.type === "error") resolve({ results, out, error });
    }, tests);
  });
}

// Returns {ok, value?} — value replaces the answer (write keeps its test results).
export async function grade(ex, v, item, onStatus) {
  switch (ex.type) {
    case "choice": case "output": case "error": return { ok: v === ex.answer };
    case "blanks": return { ok: v.every((b, i) => ex.bank[b] === ex.answers[i]) };
    case "match": return { ok: true, firstTry: v.mistakes === 0 };
    case "arrange": {
      const all = [...ex.lines, ...(ex.distractors || [])];
      const chosen = v.map((i) => all[i]);
      if (chosen.length === ex.lines.length && chosen.every((l, i) => l === ex.lines[i])) return { ok: true };
      // Another order can be just as right: run it and compare what it prints.
      if (ex.expect != null && chosen.length >= 2) {
        onStatus?.("Running your code…");
        const r = await runForOutput(chosen.join("\n"));
        return { ok: !r.failed && r.out === ex.expect };
      }
      return { ok: false };
    }
    case "write": {
      const r = await runTests(v.code, ex.tests, onStatus);
      const ok = !r.error && r.results?.length > 0 && r.results.every((t) => t.ok);
      return { ok, value: { ...v, results: r.results, output: r.out, error: r.error } };
    }
    default: return { ok: false };
  }
}

// An answer option. In a "choice", `code` marks are drawn as code; output is shown exactly as printed.
const optionText = (ex, i) => ex.type === "choice" && ex.options[i].includes("`") ? inline(ex.options[i])
  : ex.type === "output" ? outputText(ex.options[i]) : ex.options[i];

// Some options of an "output" question describe the result instead of quoting it.
export const outputText = (s) => /^(An error|Nothing|Nothing is printed)$/.test(s) ? tr(s) : s;

// What the right answer was, for the feedback banner (none for write: learners solve it themselves).
export function rightAnswer(ex) {
  switch (ex.type) {
    case "choice": case "output": return optionText(ex, ex.answer);
    case "error": return `${tr(`Line ${ex.answer + 1}`)}: ${ex.code.split("\n")[ex.answer].trim()}`;
    case "blanks": return ex.answers.join(", ");
    case "arrange": return ex.lines.join("\n");
    default: return "";
  }
}

export function Exercise({ ex, item, value, onChange, checked, onSubmit }) {
  const props = { ex, item, value, onChange, checked, onSubmit };
  switch (ex.type) {
    case "choice": case "output": return <Choice {...props} />;
    case "blanks": return <Blanks {...props} />;
    case "arrange": return <Arrange {...props} />;
    case "error": return <FindError {...props} />;
    case "match": return ex.right ? <PairUp {...props} /> : <Match {...props} />;
    default: return <p>Unknown exercise.</p>;
  }
}

/** What the user types for a question about input(): one answer per line. */
export function TypedInput({ text, className = "" }) {
  const lines = text.replace(/\n$/, "").split("\n");
  return (
    <p className={`rounded-xl bg-blue-soft px-3 py-2 text-sm font-medium text-blue-ink ${className}`}>
      The user types: {lines.map((l, i) => (
        <span key={i}>{i > 0 && ", then "}<code className="rounded bg-card px-1.5 font-mono">{l}</code></span>
      ))} {lines.length > 1 ? "(pressing Enter after each)" : "and presses Enter"}
    </p>
  );
}

const tile = "rounded-xl border bg-card font-medium transition-colors";

function Choice({ ex, item, value, onChange, checked }) {
  const mono = ex.type === "output" || ex.options.some((o) => /[()"=]/.test(o) && !o.includes("`"));
  return (
    <div className="flex flex-col gap-4">
      {ex.code && <CodeView code={ex.code} />}
      {ex.stdin && <TypedInput text={ex.stdin} />}
      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2" role="radiogroup" aria-label="Answers">
        {item.perm.options.map((oi, k) => {
          const on = value === oi;
          const state = checked && on ? (oi === ex.answer ? "border-green bg-green-soft text-green-ink" : "border-red bg-red-soft text-red-ink")
            : on ? "border-blue bg-blue-soft text-blue-ink" : "border-line hover:bg-page";
          return (
            <button key={oi} role="radio" aria-checked={on} disabled={checked} onClick={() => onChange(oi)}
              className={`${tile} flex items-center gap-3 p-4 text-left ${state}`}>
              <span className="grid size-8 shrink-0 place-items-center rounded-lg border border-line text-sm text-mute">{k + 1}</span>
              <span translate={ex.type === "output" ? "no" : undefined} className={`min-w-0 whitespace-pre-wrap ${mono ? "font-mono text-[15px]" : ""}`}>{optionText(ex, oi)}</span>
            </button>
          );
        })}
      </div>
    </div>
  );
}

function Blanks({ ex, item, value, onChange, checked }) {
  const parts = ex.code.split("___");
  const used = new Set(value.filter((x) => x !== null));
  const put = (b) => { const i = value.indexOf(null); if (i >= 0) onChange(value.map((x, j) => (j === i ? b : x))); };
  const take = (i) => onChange(value.map((x, j) => (j === i ? null : x)));
  return (
    <div className="flex flex-col gap-6">
      <pre className="overflow-x-auto rounded-xl bg-code p-4 font-mono text-[15px] leading-[2.4] text-[#e8edf5]">
        {parts.map((p, i) => (
          <span key={i}>
            {p.split("\n").map((ln, k) => <span key={k}>{k > 0 && "\n"}{highlight(ln)}</span>)}
            {i < parts.length - 1 && (
              <button disabled={checked || value[i] === null} onClick={() => take(i)} aria-label={value[i] === null ? `Gap ${i + 1}, empty` : `Gap ${i + 1}: ${ex.bank[value[i]]}. Tap to remove`}
                className={`mx-0.5 inline-block min-w-[64px] rounded-lg border-b px-2 align-middle leading-8 font-medium
                  ${value[i] === null ? "border-dashed border-[#6b7588] bg-white/5 text-transparent" : checked ? (ex.bank[value[i]] === ex.answers[i] ? "bg-green text-on-color" : "bg-red text-on-color") : "bg-blue text-on-color"}`}>
                <span translate="no">{value[i] === null ? "____" : ex.bank[value[i]]}</span>
              </button>
            )}
          </span>
        ))}
      </pre>
      <div className="flex flex-wrap justify-center gap-2" aria-label="Word bank">
        {item.perm.bank.map((b) => (
          <button key={b} disabled={checked || used.has(b)} onClick={() => put(b)}
            className={`${tile} min-h-12 px-4 font-mono ${used.has(b) ? "border-line bg-locked text-transparent" : "border-line hover:bg-page"}`}>
            <span translate="no">{ex.bank[b]}</span>
          </button>
        ))}
      </div>
    </div>
  );
}

function Arrange({ ex, item, value, onChange, checked }) {
  const all = [...ex.lines, ...(ex.distractors || [])];
  const left = item.perm.pieces.filter((i) => !value.includes(i));
  const Line = ({ i, onClick, placed }) => (
    <button disabled={checked} onClick={onClick}
      className={`${tile} w-full border-line px-3 py-2.5 text-left font-mono text-[14px] whitespace-pre ${placed ? "hover:border-red/50" : "hover:bg-page"}`}
      aria-label={placed ? `Remove: ${all[i]}` : `Add: ${all[i]}`}>
      {highlight(all[i], true)}
    </button>
  );
  return (
    <div className="flex flex-col gap-4">
      <ol className="flex min-h-[132px] flex-col gap-2 rounded-xl border border-dashed border-line bg-page p-3" aria-label="Your program">
        {value.length === 0 && <li className="m-auto text-sm font-medium text-mute">Tap lines below to build the program</li>}
        {value.map((i, k) => (
          <li key={i} className="flex items-center gap-2">
            <span className="w-5 text-right text-xs font-semibold text-mute">{k + 1}</span>
            <Line i={i} placed onClick={() => onChange(value.filter((x) => x !== i))} />
          </li>
        ))}
      </ol>
      <ul className="flex flex-col gap-2" aria-label="Lines to use">
        {left.map((i) => <li key={i}><Line i={i} onClick={() => onChange([...value, i])} /></li>)}
      </ul>
    </div>
  );
}

function FindError({ ex, value, onChange, checked }) {
  return (
    <div className="overflow-hidden rounded-xl bg-code py-2" role="radiogroup" aria-label="Code lines">
      {ex.code.split("\n").map((l, i) => {
        const on = value === i;
        const state = checked && on ? (i === ex.answer ? "bg-green/30 outline-green" : "bg-red/30 outline-red")
          : checked && i === ex.answer ? "bg-green/20" : on ? "bg-blue/30 outline-blue" : "hover:bg-white/5";
        return (
          <button key={i} role="radio" aria-checked={on} disabled={checked} onClick={() => onChange(i)}
            className={`flex w-full items-center px-4 py-2 text-left font-mono text-[14px] text-[#e8edf5] ${on ? "outline-2 -outline-offset-2" : ""} ${state}`}>
            <span className="mr-4 w-4 text-right text-[#c3cddb] select-none">{i + 1}</span>
            <span className="whitespace-pre">{highlight(l)}{l === "" && " "}</span>
          </button>
        );
      })}
    </div>
  );
}

function Match({ ex, item, value, onChange, checked }) {
  const [pick, setPick] = useState(null); // {side, i}
  const [wrong, setWrong] = useState(null);
  const matched = new Set(value.matched);
  function tap(side, i) {
    if (checked || matched.has(i)) return;
    if (!pick || pick.side === side) { setPick({ side, i }); return; }
    if (pick.i === i) {
      onChange({ ...value, matched: [...value.matched, i] });
    } else {
      onChange({ ...value, mistakes: value.mistakes + 1 });
      setWrong([pick, { side, i }]);
      setTimeout(() => setWrong(null), 600);
    }
    setPick(null);
  }
  const cell = (side, i) => {
    const isWrong = wrong?.some((w) => w.side === side && w.i === i);
    const on = pick?.side === side && pick.i === i;
    const cls = matched.has(i) ? "border-green/40 bg-green-soft text-green-ink opacity-70"
      : isWrong ? "border-red bg-red-soft text-red-ink" : on ? "border-blue bg-blue-soft text-blue-ink" : "border-line hover:bg-page";
    return (
      <button key={`${side}${i}`} disabled={matched.has(i) || checked} onClick={() => tap(side, i)} aria-pressed={on}
        className={`${tile} min-h-14 px-3 py-2 text-[15px] ${side === "l" ? "font-mono" : ""} ${cls}`}>
        {ex.pairs[i][side === "l" ? 0 : 1]}
      </button>
    );
  };
  return (
    <div className="grid grid-cols-2 gap-3">
      <div className="flex flex-col gap-3">{item.perm.left.map((i) => cell("l", i))}</div>
      <div className="flex flex-col gap-3">{item.perm.right.map((i) => cell("r", i))}</div>
    </div>
  );
}

/** Matching in an exam: the server shuffles the right column and grades it, so pairs show no right or wrong. */
function PairUp({ ex, value, onChange }) {
  const [pick, setPick] = useState(null); // {side, i}
  // The pair's number, shown on both of its tiles. value[l] is the right item chosen for left item l.
  const pairOf = (side, i) => side === "l" ? (value[i] === null ? null : i) : (value.includes(i) ? value.indexOf(i) : null);
  function tap(side, i) {
    const p = pairOf(side, i);
    if (p !== null) { onChange(value.map((x, l) => (l === p ? null : x))); setPick(null); return; }
    if (!pick || pick.side === side) { setPick({ side, i }); return; }
    const [l, r] = side === "l" ? [i, pick.i] : [pick.i, i];
    onChange(value.map((x, k) => (k === l ? r : x)));
    setPick(null);
  }
  const cell = (side, i, text) => {
    const p = pairOf(side, i), on = pick?.side === side && pick.i === i;
    const cls = p !== null || on ? "border-blue bg-blue-soft text-blue-ink" : "border-line hover:bg-page";
    return (
      <button key={`${side}${i}`} onClick={() => tap(side, i)} aria-pressed={on || p !== null}
        className={`${tile} flex min-h-14 items-center gap-2 px-3 py-2 text-[15px] ${cls}`}>
        {p !== null && <span className="grid size-6 shrink-0 place-items-center rounded-full bg-blue text-xs font-bold text-on-color">{p + 1}</span>}
        <span className={`min-w-0 flex-1 text-left break-words whitespace-pre-wrap ${side === "l" ? "font-mono" : ""}`}>{text}</span>
      </button>
    );
  };
  return (
    <div>
      <p className="mb-3 text-sm font-medium text-mute">Tap one item on each side to pair them. Tap a pair to undo it.</p>
      <div className="grid grid-cols-2 gap-3">
        <div className="flex min-w-0 flex-col gap-3">{ex.left.map((t, i) => cell("l", i, t))}</div>
        <div className="flex min-w-0 flex-col gap-3">{ex.right.map((t, i) => cell("r", i, t))}</div>
      </div>
    </div>
  );
}
