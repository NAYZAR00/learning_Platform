import { runPython } from "../python.js";

// Runs a program and writes down what every line did, so it can be replayed
// one step at a time. It uses Python's own tracing, in the browser's Python.

export interface Shown { t: string; v?: string; items?: string[]; pairs?: [string, string][]; n?: number }
export interface Step { line: number; fn: string; vars: [string, Shown][]; out: number }
export interface Trace { steps: Step[]; out: string; error: string; cut: boolean }

const MARK = "\u001eTRACE";
const MAX = 400; // steps; an endless loop stops here

const program = (code: string) => `
import sys as _sys, io as _io, json as _json, types as _types, contextlib as _ctx, traceback as _tb
_SRC = ${JSON.stringify(code)}
_steps, _buf = [], _io.StringIO()
class _Stop(BaseException): pass
_HIDE = (_types.ModuleType, _types.FunctionType, _types.BuiltinFunctionType, type)
def _text(v):
    s = repr(v)
    return s if len(s) <= 60 else s[:60] + "…"
def _show(v):
    t = type(v).__name__
    try:
        if isinstance(v, (list, tuple)):
            return {"t": t, "items": [_text(x) for x in v[:12]], "n": len(v)}
        if isinstance(v, dict):
            return {"t": t, "pairs": [[_text(k), _text(x)] for k, x in list(v.items())[:12]], "n": len(v)}
        return {"t": t, "v": _text(v)}
    except Exception:
        return {"t": t, "v": "…"}
def _note(names, line, fn):
    _steps.append({"line": line, "fn": fn, "out": len(_buf.getvalue()),
        "vars": [[k, _show(v)] for k, v in list(names.items())[:40] if not k.startswith(("__", ".")) and not isinstance(v, _HIDE)][:16]})
def _trace(frame, event, arg):
    if frame.f_code.co_filename != "<program>":
        return None
    if event == "line":
        if len(_steps) >= ${MAX}:
            raise _Stop()
        name = frame.f_code.co_name
        _note(frame.f_locals, frame.f_lineno, "" if name == "<module>" else name)
    return _trace
_env = {"__name__": "__main__", "input": input}
_err, _cut = "", False
with _ctx.redirect_stdout(_buf):
    try:
        _prog = compile(_SRC, "<program>", "exec")
        _sys.settrace(_trace)
        exec(_prog, _env)
    except _Stop:
        _cut = True
    except BaseException as e:
        _where = [f.lineno for f in _tb.extract_tb(e.__traceback__) if f.filename == "<program>"]
        _err = (f"line {_where[-1]}\\n" if _where else "") + "".join(_tb.format_exception_only(e))
    finally:
        _sys.settrace(None)
if not _cut:
    _note(_env | {"input": print}, 0, "")
print(${JSON.stringify(MARK)} + _json.dumps({"steps": _steps, "out": _buf.getvalue(), "error": _err, "cut": _cut}))
if False:
    pass
${imports(code)}`;

// Python loads a library when it sees its import, and the program above is
// only a piece of text to it. So its imports are repeated where they never run.
function imports(code: string) {
  return [...code.matchAll(/^\s*(?:import\s+([\w., ]+)|from\s+(\w+)[\w.]*\s+import\b)/gm)]
    .flatMap((m) => (m[1] ? m[1].split(",").map((x) => x.trim().split(/[\s.]/)[0]) : [m[2]]))
    .filter((x) => /^\w+$/.test(x)).map((x) => `    import ${x}\n`).join("");
}

export function trace(code: string, stdin: string, onStatus: (text: string) => void, onDone: (t: Trace) => void) {
  let text = "";
  return runPython(program(code), [], (ev: { type: string; text: string }) => {
    if (ev.type === "status") onStatus(ev.text);
    if (ev.type === "out") text += ev.text;
    if (ev.type === "error") onDone({ steps: [], out: "", error: ev.text, cut: false });
    if (ev.type === "done") {
      const at = text.lastIndexOf(MARK);
      try { onDone(JSON.parse(text.slice(at + MARK.length))); } catch { onDone({ steps: [], out: "", error: "This program can't be shown step by step.", cut: false }); }
    }
  }, "", false, stdin);
}
