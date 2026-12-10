"""One-command check of the Python course, run locally or by GitHub Actions.

  uv run python -m tools.check_all

1. Every autograded exercise in index.html: the model answer passes all of its tests, and the starter
   and an empty answer each fail at least one.
2. Every spec file and lesson folder: each planted wrong answer fails at least one test.
3. The page hangs together: lessons, exercises, grader specs, animations and pictures point at
   things that exist, and the content block parses.
Uses the same grader the page runs (page/py/grader.py), in plain CPython, and checks that py-worker.js
carries exactly that grader. Exit code 1 on problems.
"""

import glob
import importlib
import json
import os
import re
import sys
import tempfile

from . import coursepage, lessons

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "tools")
problems: list[str] = []


def content():
    s, c, modules = coursepage.read(os.path.join(ROOT, "index.html"))
    return s, c, modules


def grader():
    """The grader's grade() function, imported from page/py/grader.py.

    The page doesn't import that file: build.py copies its text into py-worker.js, which runs it in the
    browser. So also check that the copy matches; a stale py-worker.js would grade with old rules.
    """
    path = os.path.join(ROOT, "page", "py", "grader.py")
    with open(os.path.join(ROOT, "py-worker.js"), encoding="utf-8") as f:
        worker = f.read()
    with open(path, encoding="utf-8") as f:
        if json.dumps(f.read()) not in worker:
            problems.append("py-worker.js has an old copy of grader.py (run python -m tools.build)")
    return coursepage.load_module(path).grade


def lessons_in_page(modules):
    """Lesson ids, and each exercise id with its lesson."""
    ids, exs = set(), {}
    for mod in modules:
        for item in mod["items"]:
            ids.add(item["id"])
            for k, e in enumerate(item["ex"]):
                exs[e.get("id") or item["id"] + "abcd"[k]] = item["id"]
    return ids, exs


def main():
    s, c, modules = content()
    grade = grader()
    os.chdir(tempfile.mkdtemp())
    sols = {}
    for lesson in c["lessons"].values():
        for eid, e in (lesson.get("exercises") or {}).items():
            sols[eid] = e.get("solution") or ""

    # 1. model answers pass
    def run(item):
        eid, spec = item
        if eid not in sols:
            return eid, ["has a grader spec but no model answer"]
        if sys.version_info < (3, 14) and re.search(r'\bt"|\bt\'', sols[eid]):
            return eid, []  # t-strings need Python 3.14, which the page and CI use
        try:
            res = json.loads(grade(sols[eid], json.dumps(spec)))
        except Exception as ex:  # noqa: BLE001
            return eid, [f"grader crashed: {ex}"]
        return eid, [f"model answer fails '{r['name']}': {r['msg'][:160]}" for r in res if not r["ok"]]

    for eid, msgs in map(run, sorted(c["grade"].items())):  # one at a time: the grader swaps sys.stdout
        problems.extend(f"{eid}: {m}" for m in msgs)
    print(f"model answers: {len(c['grade'])} graded exercises checked")
    # 1b. the starter and an empty answer each fail at least one test, so neither ticks an exercise off
    for eid, spec in sorted(c["grade"].items()):
        for what, code in (("the starter", spec.get("starter") or ""), ("an empty answer", "")):
            if what == "the starter" and not code.strip():
                continue  # an empty starter is the empty answer, checked next
            res = json.loads(grade(code, json.dumps(spec)))
            if res and all(r["ok"] for r in res):
                problems.append(f"{eid}: {what} passes every test")
    print(f"starters and empty answers: {len(c['grade'])} graded exercises checked")
    # 2. wrong answers fail
    n_bad = 0
    for path in sorted(glob.glob(os.path.join(HERE, "specs", "*.py"))):
        name = os.path.basename(path)[:-3]
        if name == "__init__":
            continue
        m = importlib.import_module(f"tools.specs.{name}")
        for eid, spec in getattr(m, "SPECS", {}).items():
            for i, bad in enumerate(getattr(m, "BAD", {}).get(eid, [])):
                n_bad += 1
                res = json.loads(grade(bad, json.dumps(spec)))
                if all(r["ok"] for r in res):
                    problems.append(f"{eid}: planted wrong answer #{i} passes every test")
    for eid, bads in lessons.wrong_answers().items():  # exercises kept as lesson folders
        for i, bad in enumerate(bads, start=1):
            n_bad += 1
            res = json.loads(grade(bad, json.dumps(c["grade"][eid])))
            if all(r["ok"] for r in res):
                problems.append(f"{eid}: wrong answer wrong/{i} passes every test")
    print(f"wrong answers: {n_bad} checked")
    # 3. structure
    ids, exs = lessons_in_page(modules)
    for eid in c["grade"]:
        if eid not in exs:
            problems.append(f"{eid}: grader spec for an exercise that is not in any lesson")
    for eid, lid in exs.items():
        if lid in c["lessons"] and eid not in (c["lessons"][lid].get("exercises") or {}):
            problems.append(f"{eid}: listed in lesson {lid} but has no hints or model answer")
    for lid in c.get("deep", {}):
        if lid not in ids:
            problems.append(f"deep section for unknown lesson {lid}")
    for lid in re.findall(r'ANIM\.def\("([^"]+)"', s):
        if lid not in ids:
            problems.append(f"animation for unknown lesson {lid}")
    for needle in ("var ANIM", "SKEL:BEGIN", "DISK:BEGIN", 'id="course-track1"'):
        if s.count(needle) != 1:
            problems.append(f"{needle} appears {s.count(needle)} times in index.html (expected once)")
    print(f"structure: {len(ids)} lessons, {len(exs)} exercises")
    if problems:
        print("\nPROBLEMS")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("ALL GOOD")


if __name__ == "__main__":
    main()
