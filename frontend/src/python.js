// One shared Python worker for the whole page. Stopping a run ends the
// worker; the next run starts a new one.

let worker = null;
let nextId = 1;
const listeners = new Map();

function getWorker() {
  if (!worker) {
    worker = new Worker(new URL("./pyWorker.js", import.meta.url));
    worker.onmessage = ({ data }) => listeners.get(data.id)?.(data);
    // For example when the site was rebuilt and this page's worker file is gone.
    worker.onerror = () => {
      worker?.terminate();
      worker = null;
      for (const [, fn] of [...listeners]) fn({ type: "error", text: "Python couldn't start. Copy your code, reload the page and try again." });
      listeners.clear();
    };
  }
  return worker;
}

// Runs code; onEvent gets status, out, err, img, done and error events.
// With tests, it also gets a "results" event (JSON list of test results).
// Returns a stop() function.
export function runPython(code, packages, onEvent, tests = "", visibleOnly = false, stdin = "") {
  const id = nextId++;
  listeners.set(id, (ev) => {
    onEvent(ev);
    if (ev.type === "done" || ev.type === "error") listeners.delete(id);
  });
  getWorker().postMessage({ id, code, packages, tests, visibleOnly, stdin });
  return () => {
    if (!listeners.has(id)) return;
    worker?.terminate();
    worker = null;
    for (const [, fn] of listeners) fn({ type: "error", text: "Stopped." });
    listeners.clear();
  };
}

// Adds one piece of output to the list shown on a page. Text can arrive in
// parts of a line, so a piece joins the one before it when they're the same kind.
/** @param {{ type: string, text: string }[]} list @param {{ type: string, text: string }} piece */
export function addOutput(list, { type, text }) {
  const last = list[list.length - 1];
  if (last?.type === type && type !== "img") return [...list.slice(0, -1), { type, text: last.text + text }];
  return [...list, { type, text }];
}
