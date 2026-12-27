import { useEffect, useRef, useState } from "react";
import { askStation } from "../api.js";
import { addOutput, runPython } from "../python.js";
import { Icon } from "./icons.jsx";
import { Mascot } from "./brand.jsx";
import { HighlightEditor } from "./code.jsx";
import { Confirm, PageHeader } from "./kit.jsx";
import { ChatPanel } from "./Tutor.jsx";

const KEY = "playground-code", KEY_IN = "playground-input";
const read = (k) => { try { return localStorage.getItem(k); } catch { return null; } };
const write = (k, v) => { try { localStorage.setItem(k, v); } catch { /* storage is off: nothing is kept */ } };

const EXAMPLES = [
  { id: "hello", title: "Loop and print", code: `names = ["Ada", "Grace", "Alan"]\n\nfor place, name in enumerate(names, start=1):\n    print(f"{place}. Hello, {name}!")\n` },
  { id: "input", title: "Ask a question", input: "Mya\n7", code: `name = input("What's your name? ")\nnumber = int(input("Pick a number: "))\n\nprint(f"{name}, {number} times itself is {number ** 2}.")\n` },
  { id: "words", title: "Count words", code: `from collections import Counter\n\ntext = "the cat and the dog and the bird"\ncounts = Counter(text.split())\n\nfor word, n in counts.most_common(3):\n    print(f"{word:5} {'#' * n}")\n` },
  { id: "chart", title: "Draw a chart", code: `import matplotlib.pyplot as plt\n\ndays = ["Mon", "Tue", "Wed", "Thu", "Fri"]\nminutes = [15, 30, 10, 45, 25]\n\nplt.figure(figsize=(6, 3))\nplt.bar(days, minutes, color="#3E7BE0")\nplt.title("Minutes of Python")\nplt.show()\n` },
  { id: "table", title: "Explore a table", code: `import pandas as pd\n\ndf = pd.DataFrame({\n    "city": ["Oslo", "Rome", "Oslo", "Rome"],\n    "sold": [10, 25, 14, 31],\n})\nprint(df.groupby("city")["sold"].agg(["sum", "mean"]))\n` },
  { id: "db", title: "Ask a database", code: `import sqlite3\n\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE books (title TEXT, year INTEGER)")\ndb.executemany("INSERT INTO books VALUES (?, ?)", [("Dune", 1965), ("Emma", 1815)])\n\nfor row in db.execute("SELECT * FROM books ORDER BY year"):\n    print(row)\n` },
];
const IDEAS = ["Explain this code line by line", "Why doesn't it work?", "How can I make it better?", "Give me a small change to try"];

// A place to try things out. Python runs in the browser, so nothing is
// graded, and nothing leaves the computer unless the learner asks Pip.
export default function Playground({ id }) {
  const [code, setCode] = useState(() => read(KEY) ?? EXAMPLES[0].code);
  const [typed, setTyped] = useState(() => read(KEY_IN) ?? "");
  const [out, setOut] = useState([]);
  const [state, setState] = useState(""); // "running", "done" or "failed"
  const [status, setStatus] = useState("");
  const [swap, setSwap] = useState(null); // an example waiting for a yes
  const [chat, setChat] = useState(false);
  const stop = useRef(null);
  const latest = useRef(null);
  useEffect(() => { write(KEY, code); }, [code]);
  useEffect(() => { write(KEY_IN, typed); }, [typed]);
  useEffect(() => () => stop.current?.(), []);

  function run() {
    if (state === "running" || !code.trim()) return;
    let list = [];
    const add = (piece) => { list = addOutput(list, piece); setOut(list); };
    setOut([]); setState("running"); setStatus("Starting Python…");
    stop.current = runPython(code, [], (ev) => {
      if (ev.type === "status") setStatus(ev.text);
      else if (ev.type === "done") setState("done");
      else if (ev.type === "error") { add({ type: "err", text: ev.text.slice(Math.max(0, ev.text.indexOf('  File "<exec>"'))).replaceAll('File "<exec>"', "Your code") }); setState("failed"); }
      else add({ type: ev.type, text: ev.text });
    }, "", false, typed ? typed + "\n" : "");
  }
  latest.current = run; // the editor keeps the first onRun it gets

  const pick = (e) => { setCode(e.code); setTyped(e.input || ""); setOut([]); setState(""); setSwap(null); };
  const choose = (e) => {
    const safe = !code.trim() || EXAMPLES.some((x) => x.code === code);
    if (safe) pick(e); else setSwap(e);
  };
  const reads = /\binput\s*\(/.test(code);
  const text = out.filter((o) => o.type !== "img").map((o) => o.text).join("");

  return (
    <>
      <PageHeader title="Python playground">Try anything. Your code runs in this browser and stays here for next time.</PageHeader>
      <div className="mb-4 flex items-center gap-2 max-sm:-mx-4 max-sm:overflow-x-auto max-sm:px-4 max-sm:py-1 sm:flex-wrap" role="group" aria-label="Examples">
        <span className="mr-1 shrink-0 text-mute">Start from</span>
        {EXAMPLES.map((e) => <button key={e.id} type="button" className="btn btn-white min-h-10 shrink-0 px-3.5 font-medium" onClick={() => choose(e)}>{e.title}</button>)}
      </div>

      <div className="grid grid-cols-1 items-start gap-5 lg:grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)]">
        <section aria-label="Your code" className="flex min-w-0 flex-col gap-3">
          <HighlightEditor value={code} onChange={setCode} onRun={() => latest.current()} onSubmit={() => latest.current()} label="Code to run" />
          {reads && (
            <label className="block">
              <span className="font-semibold">Typed input</span><span className="block text-[15px] text-mute">Your code calls input(). Write one answer per line.</span>
              <textarea className="field mt-2 w-full font-mono" rows={3} value={typed} onChange={(e) => setTyped(e.target.value)} spellCheck={false} />
            </label>
          )}
          <div className="flex flex-wrap items-center gap-2">
            {state === "running"
              ? <button type="button" className="btn btn-danger" onClick={() => stop.current?.()}><Icon name="x" size={18} /> Stop</button>
              : <button type="button" className="btn btn-primary" onClick={run} disabled={!code.trim()}><Icon name="play" size={18} /> Run code</button>}
            <button type="button" className="btn btn-white" onClick={() => setChat(true)} aria-haspopup="dialog"><Mascot size={24} /> Ask Pip about it</button>
            <span className="text-[15px] text-mute">Ctrl or ⌘ + Enter runs your code.</span>
          </div>
        </section>

        <section aria-labelledby="out-h" className="min-w-0">
          <h2 id="out-h" className="sr-only">Output</h2>
          <div className="min-h-[280px] rounded-xl bg-code p-4 text-[#e8edf5] lg:min-h-[340px]" aria-live="polite">
            {state === "running" && out.length === 0 && <p role="status" className="text-[#aab4c5]">{status}</p>}
            {!state && <p className="text-[#aab4c5]">What your code prints appears here.</p>}
            {state === "done" && out.length === 0 && <p className="text-[#aab4c5]">It ran without a problem and printed nothing.</p>}
            {out.map((o, i) => (o.type === "img"
              ? <img key={i} src={`data:image/png;base64,${o.text}`} alt="Chart drawn by your code" className="my-2 max-w-full rounded-lg bg-white" />
              : <pre key={i} translate="no" className={`font-mono text-[14px] leading-relaxed break-words whitespace-pre-wrap ${o.type === "err" ? "text-[#ff9c97]" : ""}`}>{o.text}</pre>))}
          </div>
        </section>
      </div>

      {swap && (
        <Confirm title="Replace your code?" stay="Keep my code" go="Open the example" onStay={() => setSwap(null)} onGo={() => pick(swap)}>The example takes the place of what's in the editor.</Confirm>
      )}
      {chat && (
        <ChatPanel id={id} topic="playground" ideas={IDEAS} onClose={() => setChat(false)} subtitle="Your code goes with the question"
          greeting="Hi! I can see the code in your editor. What would you like to know?" placeholder="Ask about your code…"
          ask={(messages, onEvent, signal) => askStation(id, { mode: state === "failed" ? "error" : "ask", code, error: state === "failed" ? text : "", messages }, onEvent, signal)} />
      )}
    </>
  );
}
