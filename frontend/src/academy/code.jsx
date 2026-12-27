import { Suspense, lazy, useRef } from "react";
import { tr } from "../i18n/index.js";
import Boundary from "../Boundary.jsx";

// Lesson text: `code`, **bold**, and ``` fenced blocks ```.
export function Rich({ text, className = "" }) {
  const blocks = tr(text).split(/```\n?/);
  return (
    <div className={className}>
      {blocks.map((b, i) =>
        i % 2 ? <CodeView key={i} code={b.replace(/\n$/, "")} className="my-2" />
          : b.split(/\n{2,}/).filter((p) => p.trim()).map((p, j) => <Para key={`${i}-${j}`} text={tr(p)} plain={!text.includes("\n")} />))}
    </div>
  );
}

// A paragraph, with "- " lines shown as a bulleted list and "| a | b |"
// lines as a table (the first row is the header; a "|---|" row is skipped).
// `plain`: a one-line text such as "* repeats the string." is never a list.
function Para({ text, plain }) {
  const groups = [];
  for (const line of text.split("\n")) {
    const item = !plain && /^\s*[-*] (.*)/.exec(line);
    const row = /^\s*\|(.*)\|\s*$/.exec(line);
    const last = groups[groups.length - 1];
    if (row) {
      if (/^[\s|:-]+$/.test(row[1])) continue;
      const cells = row[1].split(/(?<!\\)\|/).map((c) => c.trim().replaceAll("\\|", "|"));
      if (last?.table) last.rows.push(cells); else groups.push({ table: true, rows: [cells] });
    } else if (item) {
      if (last?.list) last.items.push(item[1]); else groups.push({ list: true, items: [item[1]] });
    } else if (last && !last.list && !last.table) last.text += "\n" + line;
    else groups.push({ text: line });
  }
  return groups.map((g, k) => g.table ? <Table key={k} rows={g.rows} />
    : g.list
    ? <ul key={k} className="mb-2 flex list-disc flex-col gap-1 pl-6 marker:text-green last:mb-0">{g.items.map((t, n) => <li key={n}>{inline(t)}</li>)}</ul>
    : <p key={k} className="mb-2 last:mb-0">{inline(g.text)}</p>);
}

function Table({ rows }) {
  const [head, ...body] = rows;
  return (
    <div className="mb-2 overflow-x-auto rounded-xl border border-line bg-card last:mb-0">
      <table className="w-full text-left text-[15px]">
        <thead className="bg-page"><tr>{head.map((h, i) => <th key={i} scope="col" className="px-3 py-2 font-bold">{inline(h)}</th>)}</tr></thead>
        <tbody>
          {body.map((r, i) => (
            <tr key={i} className="border-t border-line align-top">
              {r.map((cell, j) => <td key={j} className="px-3 py-2 font-normal">{inline(cell)}</td>)}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

// **bold** only when the stars hug the words, so maths like `2 ** 3 ** 2`
// written outside backticks stays as it is.
export function inline(s) {
  return tr(s).split(/(`[^`]+`|\*\*(?=[^\s*])(?:`[^`]+`|[^*`])+(?<!\s)\*\*)/).map((part, i) => {
    if (i % 2 && part.startsWith("`"))
      return <code key={i} className="rounded-md bg-ink/[.07] px-1.5 py-0.5 font-mono text-[.9em] font-normal text-ink">{part.slice(1, -1)}</code>;
    if (i % 2) return <b key={i} className="font-semibold">{part.includes("`") ? inline(part.slice(2, -2)) : part.slice(2, -2)}</b>;
    return part;
  });
}

// A small Python colourer: comments, strings, numbers, keywords, builtins.
const TOKEN = /(#.*$)|(f?"(?:[^"\\]|\\.)*"?|f?'(?:[^'\\]|\\.)*'?)|(\b\d+(?:\.\d+)?\b)|(\b(?:if|elif|else|for|while|in|and|or|not|is|def|return|class|import|from|as|True|False|None|break|continue|pass|with|try|except|finally|raise|lambda|yield|assert|del|global|nonlocal)\b|(?<=^[ \t]*)(?:match|case)(?=[ \t]+\S.*:[ \t]*(?:#.*)?$))|(\b(?:print|len|int|float|str|bool|type|range|input|list|dict|set|tuple|round|abs|min|max|sum|sorted|reversed|enumerate|zip|map|filter|isinstance|any|all|super|self)\b)/gm;
const DARK = ["text-[#8a94a6] italic", "text-[#9fe870]", "text-[#ffc857]", "text-[#ff8fb1] font-medium", "text-[#7cc7ff]"];
// For code on answer tiles: the same roles, readable in light and dark mode.
const LIGHT = ["text-mute italic", "text-green-ink", "text-orange-ink", "text-pink-ink font-medium", "text-blue-ink"];

export function highlight(line, light = false) {
  const COLOR = light ? LIGHT : DARK;
  const out = [];
  let last = 0, m;
  TOKEN.lastIndex = 0;
  while ((m = TOKEN.exec(line))) {
    if (m.index > last) out.push(line.slice(last, m.index));
    const g = m.slice(1).findIndex((x) => x !== undefined);
    out.push(<span key={m.index} className={COLOR[g]}>{m[0]}</span>);
    last = m.index + m[0].length;
    if (m[0].length === 0) TOKEN.lastIndex++;
  }
  if (last < line.length) out.push(line.slice(last));
  return out;
}

export function CodeView({ code, className = "", numbers = false }) {
  const lines = code.split("\n");
  return (
    <pre className={`overflow-x-auto rounded-xl bg-code p-4 font-mono text-[14px] leading-relaxed text-[#e8edf5] ${className}`}>
      {lines.map((l, i) => (
        <div key={i} className="whitespace-pre">
          {numbers && <span className="mr-4 inline-block w-4 text-right text-[#8a94a6] select-none">{i + 1}</span>}
          {highlight(l)}{l === "" && " "}
        </div>
      ))}
    </pre>
  );
}

// A plain code editor: a textarea with Tab for indent and auto-indent on Enter.
function PlainEditor({ value, onChange, label = "Your code", onSubmit }) {
  const ref = useRef(null);
  function onKeyDown(e) {
    const ta = e.currentTarget, { selectionStart: a, selectionEnd: b } = ta;
    if ((e.metaKey || e.ctrlKey) && e.key === "Enter") { e.preventDefault(); onSubmit?.(); return; }
    if (e.key === "Tab" && !e.shiftKey) {
      e.preventDefault();
      edit(ta, a, b, "    ");
    } else if (e.key === "Enter") {
      const lineStart = value.lastIndexOf("\n", a - 1) + 1;
      const indent = value.slice(lineStart).match(/^ */)[0];
      const extra = value.slice(lineStart, a).trimEnd().endsWith(":") ? "    " : "";
      e.preventDefault();
      edit(ta, a, b, "\n" + indent + extra);
    }
  }
  function edit(ta, a, b, text) {
    const next = value.slice(0, a) + text + value.slice(b);
    onChange(next);
    requestAnimationFrame(() => { ta.selectionStart = ta.selectionEnd = a + text.length; });
  }
  const rows = Math.max(6, value.split("\n").length + 1);
  return (
    <textarea ref={ref} aria-label={label} value={value} onChange={(e) => onChange(e.target.value)} onKeyDown={onKeyDown}
      spellCheck={false} autoCapitalize="off" autoCorrect="off" rows={rows}
      className="w-full resize-y rounded-xl border border-code bg-code p-4 font-mono text-[14px] leading-relaxed text-[#e8edf5] caret-green outline-none focus:border-blue" />
  );
}

// A code editor with syntax colours and line numbers: a transparent textarea
// over a coloured copy of the code. Tab indents, Shift+Tab dedents, Enter
// keeps the indent; Ctrl/Cmd+Enter runs, Ctrl/Cmd+Shift+Enter submits.
function LightEditor({ value, onChange, onRun, onSubmit, label = "Code editor", minLines = 14 }) {
  const pre = useRef(null);
  const lines = value.split("\n");
  const rows = Math.max(minLines, lines.length + 1);
  function onKeyDown(e) {
    const ta = e.currentTarget, { selectionStart: a, selectionEnd: b } = ta;
    if ((e.metaKey || e.ctrlKey) && e.key === "Enter") {
      e.preventDefault();
      (e.shiftKey ? onSubmit : onRun)?.();
      return;
    }
    const lineStart = value.lastIndexOf("\n", a - 1) + 1;
    if (e.key === "Tab" && e.shiftKey) {
      e.preventDefault();
      const cut = value.slice(lineStart).match(/^ {1,4}/)?.[0].length || 0;
      if (cut) set(ta, value.slice(0, lineStart) + value.slice(lineStart + cut), Math.max(lineStart, a - cut));
    } else if (e.key === "Tab") {
      e.preventDefault();
      set(ta, value.slice(0, a) + "    " + value.slice(b), a + 4);
    } else if (e.key === "Enter") {
      const indent = value.slice(lineStart).match(/^ */)[0];
      const extra = value.slice(lineStart, a).trimEnd().endsWith(":") ? "    " : "";
      e.preventDefault();
      set(ta, value.slice(0, a) + "\n" + indent + extra + value.slice(b), a + 1 + indent.length + extra.length);
    } else if (e.key === "Backspace" && a === b && a > lineStart && /^ +$/.test(value.slice(lineStart, a)) && (a - lineStart) % 4 === 0) {
      e.preventDefault();
      set(ta, value.slice(0, a - 4) + value.slice(a), a - 4);
    }
  }
  function set(ta, next, caret) {
    onChange(next);
    requestAnimationFrame(() => { ta.selectionStart = ta.selectionEnd = caret; });
  }
  const box = "m-0 whitespace-pre p-4 pl-14 font-mono text-[14px] leading-[1.6]";
  return (
    <div className="relative overflow-hidden rounded-xl bg-code focus-within:ring-3 focus-within:ring-blue">
      <div aria-hidden="true" className="pointer-events-none absolute inset-y-0 left-0 w-11 border-r border-white/10 bg-black/15 py-4 pr-2 text-right font-mono text-[13px] leading-[1.6] text-[#8a94a6] select-none" style={{ fontSize: 14 }}>
        {Array.from({ length: rows }, (_, i) => <div key={i}>{i + 1}</div>)}
      </div>
      <pre ref={pre} aria-hidden="true" className={`${box} pointer-events-none absolute inset-0 overflow-hidden text-[#e8edf5]`}>
        {lines.map((l, i) => <div key={i}>{highlight(l)}{l === "" && " "}</div>)}
      </pre>
      <textarea aria-label={label} value={value} rows={rows} wrap="off" spellCheck={false} autoCapitalize="off" autoCorrect="off" autoComplete="off"
        onChange={(e) => onChange(e.target.value)} onKeyDown={onKeyDown}
        onScroll={(e) => { if (pre.current) pre.current.scrollLeft = e.currentTarget.scrollLeft; }}
        className={`${box} relative block w-full resize-none overflow-x-auto overflow-y-hidden bg-transparent text-transparent caret-white outline-none selection:bg-blue/40`} />
    </div>
  );
}

// Monaco, the editor from VS Code, on computers. It isn't made for touch
// screens, so phones and tablets keep the light editors above, which also
// stand in while Monaco loads, or if it can't.
const Monaco = lazy(() => import("../editor/Monaco.tsx"));
const touch = matchMedia("(pointer: coarse)").matches || matchMedia("(max-width: 767px)").matches;

export function HighlightEditor(props) {
  if (touch) return <LightEditor {...props} />;
  const light = <LightEditor {...props} />;
  return <Boundary fallback={light}><Suspense fallback={light}><Monaco {...props} /></Suspense></Boundary>;
}

export function CodeEditor(props) {
  if (touch) return <PlainEditor {...props} />;
  const plain = <PlainEditor {...props} />;
  return <Boundary fallback={plain}><Suspense fallback={plain}><Monaco label="Your code" minLines={6} {...props} /></Suspense></Boundary>;
}
