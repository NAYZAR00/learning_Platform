/* Runs Python in the browser with Pyodide, off the main thread.
   Messages in:  {id, code, packages}
   Messages out: {id, type: "status"|"out"|"err"|"img"|"done"|"error", text?} */

const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/";
let ready = null;
let current = null; // id of the run in progress
let printed = ""; // everything the current run printed, for tests (_OUTPUT)
let queue = Promise.resolve(); // runs go one at a time, in order

function post(type, text, id = current) {
  self.postMessage({ id, type, text });
}

function boot() {
  if (!ready) {
    ready = (async () => {
      post("status", "Loading Python (the first run takes about 10 to 30 seconds)…");
      importScripts(PYODIDE + "pyodide.js");
      const py = await self.loadPyodide({ indexURL: PYODIDE });
      // Pass output on exactly as written: "batched" would end every flush with a new line.
      const outText = new TextDecoder();
      const errText = new TextDecoder();
      py.setStdout({ write: (buf) => { const s = outText.decode(buf, { stream: true }); printed += s; post("out", s); return buf.length; } });
      py.setStderr({ write: (buf) => { post("err", errText.decode(buf, { stream: true })); return buf.length; } });
      // Draw charts to images instead of a window.
      await py.runPythonAsync(`
import os, warnings
os.environ["MPLBACKEND"] = "AGG"
warnings.filterwarnings("ignore", message="(?s).*pyarrow")
warnings.filterwarnings("ignore", message=".*non-GUI backend")
`);
      return py;
    })();
  }
  return ready;
}

// pandas cannot open URLs in the browser by itself; fetch them for it.
const PANDAS_URLS = `
import pandas as _pd
from pyodide.http import open_url as _open_url
if not getattr(_pd.read_csv, "_browser", False):
    _orig = _pd.read_csv
    def _read_csv(f, *a, **k):
        if isinstance(f, str) and f.startswith(("http://", "https://")):
            f = _open_url(f)
        return _orig(f, *a, **k)
    _read_csv._browser = True
    _pd.read_csv = _read_csv
`;

// Send every open matplotlib figure back as a PNG, then close them.
const COLLECT_FIGURES = `
import sys
_imgs = []
if "matplotlib.pyplot" in sys.modules:
    import io, base64
    import matplotlib.pyplot as _plt
    for _n in _plt.get_fignums():
        _buf = io.BytesIO()
        _plt.figure(_n).savefig(_buf, format="png", bbox_inches="tight", dpi=110)
        _imgs.append(base64.b64encode(_buf.getvalue()).decode())
    _plt.close("all")
_imgs
`;

// Python keeps unfinished lines in memory; send them before moving on.
const FLUSH = "import sys as _sys\n_sys.stdout.flush()\n_sys.stderr.flush()";

// One Python serves every run, so forget what the last program set up:
// its logging handlers and levels, and any modules it wrote in this folder.
const RESET = `
import os as _os, sys as _sys
if "logging" in _sys.modules:
    import logging as _logging
    for _h in _logging.root.handlers[:]:
        _logging.root.removeHandler(_h)
        _h.close()
    _logging.root.setLevel(_logging.WARNING)
    _logging.root.manager.loggerDict.clear()
    _logging.disable(_logging.NOTSET)
_here = _os.getcwd()
for _name, _mod in list(_sys.modules.items()):
    _file = getattr(_mod, "__file__", None)
    if _name != "__main__" and _file and _os.path.abspath(_file).startswith(_here + "/"):
        del _sys.modules[_name]
import importlib as _importlib
_importlib.invalidate_caches()
`;

const INPUT = `
import io as _io
_stdin = _io.StringIO(_STDIN)
def input(prompt=""):
    line = _stdin.readline()
    if not line:
        print(prompt)
        raise EOFError("input() has no typed input here: type it in the Typed input box")
    line = line.removesuffix("\\n")
    print(str(prompt) + line)
    return line
`;

// Test helpers for challenges: check(name, fn, expected, hidden=False)
// and check_raises(name, fn, ExceptionType, hidden=False).
const HARNESS = `
import math as _math
_results = []

def _same(got, expected, tol=1e-6):
    if hasattr(got, "tolist") and not isinstance(got, (str, bytes)):
        got = got.tolist()
    if hasattr(expected, "tolist") and not isinstance(expected, (str, bytes)):
        expected = expected.tolist()
    if isinstance(got, bool) or isinstance(expected, bool) or got is None or expected is None:
        return got == expected
    if isinstance(got, (int, float)) and isinstance(expected, (int, float)):
        return _math.isclose(got, expected, rel_tol=tol, abs_tol=tol)
    if isinstance(got, (list, tuple)) and isinstance(expected, (list, tuple)):
        return len(got) == len(expected) and all(_same(g, e, tol) for g, e in zip(got, expected))
    if isinstance(got, dict) and isinstance(expected, dict):
        return got.keys() == expected.keys() and all(_same(got[k], expected[k], tol) for k in got)
    return got == expected

def _short(v):
    s = repr(v.tolist() if hasattr(v, "tolist") else v)
    return s if len(s) < 200 else s[:200] + "…"

def check(name, fn, expected, hidden=False):
    if hidden and _VISIBLE_ONLY:
        return
    try:
        got = fn()
        ok = _same(got, expected)
        msg = "" if ok else ("this hidden test failed" if hidden else f"expected {_short(expected)}, got {_short(got)}")
    except Exception as e:
        ok, msg = False, f"{type(e).__name__}: {e}"
    _results.append({"name": "hidden test" if hidden else name, "ok": bool(ok), "hidden": hidden, "msg": msg})

def _exec_with(values):
    import io, re, contextlib
    code = _CODE
    for k, v in values.items():
        code = re.sub(rf"^{k}\\s*=.*$", f"{k} = {v!r}", code, count=1, flags=re.M)
    buf, env = io.StringIO(), {"__name__": "__main__"}
    with contextlib.redirect_stdout(buf):
        exec(code, env)
    return buf.getvalue().strip(), env

def run_with(**values):
    """Runs the learner's code again with other starting values (the first
    line assigning each name is replaced) and returns what it printed."""
    return _exec_with(values)[0]

def rerun(**values):
    """Like run_with, but returns the variables the code ended with."""
    return _exec_with(values)[1]

def check_raises(name, fn, exc, hidden=False):
    if hidden and _VISIBLE_ONLY:
        return
    try:
        fn()
        ok, msg = False, f"expected {exc.__name__} to be raised"
    except exc:
        ok, msg = True, ""
    except Exception as e:
        ok, msg = False, f"expected {exc.__name__}, got {type(e).__name__}: {e}"
    if hidden and not ok:
        msg = "this hidden test failed"
    _results.append({"name": "hidden test" if hidden else name, "ok": ok, "hidden": hidden, "msg": msg})
`;

self.onmessage = ({ data }) => {
  post("status", "Waiting for the other lesson to finish…", data.id);
  queue = queue.then(() => run(data));
};

async function run(data) {
  current = data.id;
  let ns;
  try {
    const py = await boot();
    post("status", "Loading packages…");
    if (data.packages?.length) await py.loadPackage(data.packages);
    await py.loadPackagesFromImports(data.code);
    if (data.code.includes("read_csv")) await py.runPythonAsync(PANDAS_URLS);
    post("status", "Running…");
    printed = "";
    ns = py.globals.get("dict")(); // fresh variables for every run
    ns.set("__name__", "__main__"); // as when a file is run directly
    // input() reads the typed lines given with the run and echoes them, as a terminal does.
    ns.set("_STDIN", data.stdin || "");
    await py.runPythonAsync(RESET, { globals: py.globals.get("dict")() });
    await py.runPythonAsync(INPUT, { globals: ns });
    try {
      await py.runPythonAsync(data.code, { globals: ns });
    } finally {
      await py.runPythonAsync(FLUSH);
    }
    if (data.tests) {
      post("status", "Running tests…");
      ns.set("_VISIBLE_ONLY", !!data.visibleOnly);
      ns.set("_OUTPUT", printed);
      ns.set("_CODE", data.code);
      await py.runPythonAsync(HARNESS, { globals: ns });
      await py.loadPackagesFromImports(data.tests);
      await py.runPythonAsync(data.tests, { globals: ns });
      post("results", await py.runPythonAsync("import json as _json\n_json.dumps(_results)", { globals: ns }));
    }
    const imgs = await py.runPythonAsync(COLLECT_FIGURES);
    for (const b64 of imgs.toJs()) post("img", b64);
    imgs.destroy();
    post("done");
  } catch (e) {
    post("error", String(e.message || e));
  } finally {
    ns?.destroy();
  }
}
