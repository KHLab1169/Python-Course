"""Check autograder specs: the official solution must pass every case; each bad answer, the starter and
an empty answer must fail one. Exit code 1 on problems.
usage: uv run python -m tools.harness tools/specs/b8_challenges.py [more spec files ...]"""

import importlib
import json
import os
import sys
import tempfile

from . import coursepage

PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "page")
grader = coursepage.load_module(os.path.join(PAGE, "py", "grader.py"))
d = coursepage.load_data("content")


def solution(eid):
    for lesson in d["lessons"].values():
        if eid in lesson.get("exercises", {}):
            return lesson["exercises"][eid]["solution"]


ok = True
SPEC_FILES = [os.path.abspath(p) for p in sys.argv[1:]]
os.chdir(tempfile.mkdtemp())
for path in SPEC_FILES:
    m = importlib.import_module("tools.specs." + os.path.splitext(os.path.basename(path))[0])
    for eid, spec in m.SPECS.items():
        sol = m.SOLUTIONS.get(eid) or solution(eid)
        res = json.loads(grader.grade(sol, json.dumps(spec)))
        bad_sol = [r for r in res if not r["ok"]]
        line = f"{eid}: solution {len(res) - len(bad_sol)}/{len(res)}"
        if bad_sol:
            ok = False
            line += "  FAIL " + " | ".join(f"{r['name']}: {r['msg'][:200]}" for r in bad_sol)
        for i, bad in enumerate(m.BAD.get(eid, [])):
            r2 = json.loads(grader.grade(bad, json.dumps(spec)))
            if all(r["ok"] for r in r2):
                ok = False
                line += f"  BAD#{i} PASSED (should fail)"
            else:
                line += f"  bad#{i} ok"
        if not m.BAD.get(eid):
            line += "  (no bad answers!)"
        for what, code in (("starter", spec.get("starter") or ""), ("empty answer", "")):
            r3 = json.loads(grader.grade(code, json.dumps(spec)))
            if r3 and all(r["ok"] for r in r3):
                ok = False
                line += f"  {what.upper()} PASSES (should fail)"
        print(line)
print("ALL GOOD" if ok else "PROBLEMS")
sys.exit(0 if ok else 1)
