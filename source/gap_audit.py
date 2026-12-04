"""Find Track 1 exercises whose model answer relies on a feature last taught several lessons earlier."""
import json, re, subprocess
s = open("page.html").read()
t = '<script type="application/json" id="pycc-content">'; a = s.index(t) + len(t); b = s.index("</script>", a)
c = json.loads(s[a:b])
order = json.loads(subprocess.run(["node", "-e", """
const fs=require('fs');const s=fs.readFileSync('page.html','utf8');const p=s.indexOf('\\nvar PRACTICE=');const b=s.indexOf('\\nvar MA=');
const M=new Function(s.slice(p,b)+';return M;')();console.log(JSON.stringify(M.map(m=>m.items.filter(i=>i.kind==='lesson'||!i.kind).map(i=>[i.id,i.t,i.ex.map(e=>[e.id,e.t])]))));
"""], capture_output=True, text=True, check=True).stdout)
lessons = [x for mod in order for x in mod]
FEATS = {
    "// (whole division)": r"//", "% (remainder)": r"(?<![%'\"])\s%\s", "round()": r"\bround\(", "f-strings": r"\bf['\"]",
    "str.format()": r"\.format\(", "slicing [a:b]": r"\[[^\]\n]*:[^\]\n]*\]", "for loops": r"^\s*for\b", "while loops": r"^\s*while\b",
    "if/elif/else": r"^\s*(if|elif)\b", "range()": r"\brange\(", "len()": r"\blen\(", ".split()": r"\.split\(", ".join()": r"\.join\(",
    "lists": r"\.append\(|\[\]", "dicts": r"\{\s*['\"]|\bdict\(|\.items\(\)|\.get\(", "sets": r"\bset\(", "tuples/unpacking": r"^\s*\w+\s*,\s*\w+\s*=",
    "sorted()/.sort()": r"\bsorted\(|\.sort\(", "def functions": r"^\s*def\b", "try/except": r"^\s*try:", 
    "str methods (upper/lower/strip/replace)": r"\.(upper|lower|strip|replace|title)\(", "min()/max()/sum()": r"\b(min|max|sum)\(",
    "import math": r"\bimport math|from math", "abs()": r"\babs\(", "in (membership)": r"\bif\b[^\n]*\bin\b", "enumerate()": r"\benumerate\(",
    "zip()": r"\bzip\(", "list comprehension": r"\[[^\]\n]*\bfor\b[^\]\n]*\bin\b", "lambda": r"\blambda\b",
}
def teach_text(lid):
    parts = []
    d = c["deep"].get(lid)
    if d:
        parts += d["idea"] + d["how"] + [x["code"] for x in d["examples"]]
    e = c["lessons"].get(lid, {}).get("example")
    if e: parts.append(e["code"])
    return re.sub(r"^(>>>|\.\.\.) ?", "", "\n".join(parts), flags=re.M)
taught = {lid: teach_text(lid) for lid, _, _ in lessons}
pos = {lid: k for k, (lid, _, _) in enumerate(lessons)}
rows = []
for k, (lid, title, exs) in enumerate(lessons):
    if not re.match(r"^\d+\.\d+$", lid) or int(lid.split(".")[0]) > 7:
        continue
    for eid, et in exs:
        sol = c["lessons"].get(lid, {}).get("exercises", {}).get(eid, {}).get("solution", "")
        if not sol or c["lessons"][lid]["exercises"][eid].get("lang", "python") != "python":
            continue
        for name, pat in FEATS.items():
            if not re.search(pat, sol, re.M): continue
            seen = [j for j in range(k + 1) if re.search(pat, taught[lessons[j][0]], re.M)]
            if not seen:
                rows.append((eid, et, name, "never taught before this point", 99)); continue
            last = max(seen)
            gap = k - last
            if gap >= 3:
                rows.append((eid, et, name, f"last taught in {lessons[last][0]} ({gap} lessons back)", gap))
for r in sorted(rows, key=lambda r: (pos[re.sub(r'[a-z]$', '', r[0])], r[0])):
    print(f"{r[0]:6} {r[1][:46]:46} | {r[2]:34} | {r[3]}")
print(len(rows), "possible gaps")
