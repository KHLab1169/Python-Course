"""Find exercises in any track whose model answer uses something the course has not shown yet.

Lessons are read in course order: Track 1, then Track 2, then Track 3. A feature counts as shown
once it appears in a lesson's example, idea, how-to list or worked examples. An exercise is reported
when its model answer uses a feature that no lesson up to and including its own has shown.
usage: python3 source/gap_audit_all.py [index.html]
"""
import json, re, subprocess, sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(PATH, encoding="utf-8").read()
t = '<script type="application/json" id="pycc-content">'
a = s.index(t) + len(t)
c = json.loads(s[a:s.index("</script>", a)])
m = s.index("\nvar M=")
pre = s.rfind("\nvar PRACTICE=", 0, m)
end = s.index("\n", s.index("\nvar MPF=") + 1)
js = s[pre if pre != -1 else m:end] + "\nprocess.stdout.write(JSON.stringify([].concat(M,MA,MPF).map(function(m){return m.items.map(function(i){return [i.id,i.t,i.ex.map(function(e,k){return e.id||(i.id+'abcd'[k]);})];});})));"
order = [x for mod in json.loads(subprocess.run(["node"], input=js, capture_output=True, text=True, check=True).stdout) for x in mod]

FEATS = {
    "class": r"^\s*class\s", "@dataclass": r"@dataclass", "@property": r"@property", "decorator (@name)": r"^\s*@\w+(?!.*dataclass|.*property)",
    "yield (generator)": r"\byield\b", "with statement": r"^\s*with\s", "async/await": r"\basync\s+def\b|\bawait\b",
    "match statement": r"^\s*match\s.+:\s*$", "walrus :=": r":=", "lambda": r"\blambda\b", "*args/**kwargs": r"\(\s*[^)]*\*\*?\w+",
    "list comprehension": r"\[[^\]\n]*\bfor\b[^\]\n]*\bin\b", "dict comprehension": r"\{[^}\n]*:[^}\n]*\bfor\b[^}\n]*\bin\b",
    "generator expression": r"\((?:[^()\n]|\([^()\n]*\))*\bfor\b[^()\n]*\bin\b[^()\n]*\)",
    "type hints": r"def \w+\([^)]*:\s*[A-Za-z]|\)\s*->", "f-string format spec": r"\{[^}\n]*:[<>^]?\d*[.,]?\d*[dfsx%]\}",
    "try/except": r"^\s*try:", "raise": r"^\s*raise\b", "custom exception": r"class \w+\((\w*Error|Exception)\)",
    "global/nonlocal": r"^\s*(global|nonlocal)\b", "dunder method": r"def __(?!init__)\w+__\(",
    "enumerate()": r"\benumerate\(", "zip()": r"\bzip\(", "sorted(key=)": r"\bsorted\([^)]*key=|\.sort\([^)]*key=",
    "any()/all()": r"\b(any|all)\(", "isinstance()": r"\bisinstance\(", "map()/filter()": r"\b(map|filter)\(",
    "import json": r"\bimport json\b", "import re": r"\bimport re\b", "pathlib": r"\bpathlib\b|\bPath\(",
    "collections": r"\bfrom collections import|\bcollections\.", "itertools": r"\bitertools\b", "functools": r"\bfunctools\b|\blru_cache\b",
    "argparse": r"\bargparse\b", "logging": r"\bimport logging\b", "csv module": r"\bimport csv\b", "sqlite3": r"\bsqlite3\b",
    "datetime": r"\bdatetime\b", "random": r"\bimport random\b|\bfrom random\b", "subprocess": r"\bsubprocess\b",
    "typing": r"\bfrom typing import|\btyping\.", "contextlib": r"\bcontextlib\b", "unittest/pytest": r"\bimport (unittest|pytest)\b|\bdef test_",
    "abc / abstract": r"\bfrom abc import|\babstractmethod\b", "threading/concurrent": r"\bthreading\b|\bconcurrent\.futures\b",
    "os module": r"\bimport os\b|\bos\.\w", "sys module": r"\bimport sys\b|\bsys\.\w",
}


def strip(code):
    code = re.sub(r"^(>>>|\.\.\.) ?", "", code, flags=re.M)
    code = re.sub(r"#[^\n]*", "", code)
    return code


def teach(lid):
    parts, d = [], c["deep"].get(lid) or {}
    parts += d.get("idea", []) + d.get("how", []) + [x.get("code", "") for x in d.get("examples", [])]
    e = c["lessons"].get(lid, {}).get("example")
    if e:
        parts.append(e.get("code", ""))
    txt = "\n".join(parts)
    return strip(txt + "\n" + "\n".join(re.findall(r"`([^`]+)`", txt)))


first = {}
for k, (lid, _, _) in enumerate(order):
    tx = teach(lid)
    for f, rx in FEATS.items():
        if f not in first and re.search(rx, tx, re.M):
            first[f] = k
rows = []
for k, (lid, title, exs) in enumerate(order):
    for eid in exs:
        e = (c["lessons"].get(lid, {}).get("exercises") or {}).get(eid) or {}
        if (e.get("lang") or "python") != "python" or not e.get("solution"):
            continue
        sol = strip(e["solution"])
        late = [f for f, rx in FEATS.items() if re.search(rx, sol, re.M) and first.get(f, 10**9) > k]
        if late:
            rows.append((eid, title, ", ".join(f + (f" (first shown in {order[first[f]][0]})" if f in first else " (never shown)") for f in late)))
for r in rows:
    print(f"{r[0]:8} {r[1][:40]:40} | {r[2]}")
print(len(rows), "exercises use something not shown yet")
