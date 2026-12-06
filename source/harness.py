"""Check autograder specs: the official solution must pass every case, each bad answer must fail one.
usage: uv run source/harness.py source/specs/b8_challenges.py [more spec files ...]"""

import importlib.util
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "page")
G = {}
exec(compile(open(os.path.join(PAGE, "py", "grader.py"), encoding="utf-8").read(), "grader.py", "exec"), G)
d = json.load(open(os.path.join(PAGE, "data", "content.json"), encoding="utf-8"))


def solution(eid):
    for lesson in d["lessons"].values():
        if eid in lesson.get("exercises", {}):
            return lesson["exercises"][eid]["solution"]


ok = True
SPEC_FILES = [os.path.abspath(p) for p in sys.argv[1:]]
os.chdir(tempfile.mkdtemp())
for path in SPEC_FILES:
    spec_mod = importlib.util.spec_from_file_location("m", os.path.abspath(path))
    m = importlib.util.module_from_spec(spec_mod)
    spec_mod.loader.exec_module(m)
    for eid, spec in m.SPECS.items():
        sol = m.SOLUTIONS.get(eid) or solution(eid)
        res = json.loads(G["grade"](sol, json.dumps(spec)))
        bad_sol = [r for r in res if not r["ok"]]
        line = f"{eid}: solution {len(res) - len(bad_sol)}/{len(res)}"
        if bad_sol:
            ok = False
            line += "  FAIL " + " | ".join(f"{r['name']}: {r['msg'][:200]}" for r in bad_sol)
        for i, bad in enumerate(m.BAD.get(eid, [])):
            r2 = json.loads(G["grade"](bad, json.dumps(spec)))
            if all(r["ok"] for r in r2):
                ok = False
                line += f"  BAD#{i} PASSED (should fail)"
            else:
                line += f"  bad#{i} ok"
        if not m.BAD.get(eid):
            line += "  (no bad answers!)"
        print(line)
print("ALL GOOD" if ok else "PROBLEMS")
