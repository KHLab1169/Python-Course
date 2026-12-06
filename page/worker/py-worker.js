// Python Course: runs learner code in Pyodide, off the main thread
import { loadPyodide } from "./pyodide/pyodide.mjs";   // Pyodide 314 runs in module workers
// The grader is page/py/grader.py; source/build.py puts its text here.
const GRADER = __GRADER_SOURCE__;
let py = null;
(async () => {
  try {
    const base = new URL("pyodide/", self.location.href).href;
    // The host only serves web file types, so the stdlib zip ships with a .wasm extension.
    // Pyodide 314 (Python 3.14) has sqlite3 in its standard library, so no extra wheel is needed.
    py = await loadPyodide({ indexURL: base, stdLibURL: base + "python_stdlib.zip.wasm" });
    // Time zone data (the tzdata wheel, a zip) so zoneinfo works; skipped quietly if it is missing.
    try {
      const r = await fetch(base + "tzdata.whl.wasm");
      if (r.ok) py.unpackArchive(await r.arrayBuffer(), "zip", { extractDir: py.runPython("import site; site.getsitepackages()[0]") });
    } catch (e) { /* zoneinfo then reports the missing zone itself */ }
    py.runPython(GRADER);
    postMessage({ type: "ready" });
  } catch (e) { postMessage({ type: "fail", error: String(e && e.message || e) }); }
})();
onmessage = async (ev) => {
  const m = ev.data || {};
  try {
    if (m.type === "run") postMessage({ id: m.id, result: py.globals.get("run")(m.code, m.stdin || "") });
    else if (m.type === "grade") postMessage({ id: m.id, result: py.globals.get("grade")(m.code, m.spec) });
    else if (m.type === "style") postMessage({ id: m.id, result: py.globals.get("style")(m.code) });
  } catch (e) { postMessage({ id: m.id, error: String(e && e.message || e) }); }
};
