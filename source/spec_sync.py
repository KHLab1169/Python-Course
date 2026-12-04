"""Copy chosen exercises from specs/b4_practice.py and b5_practice.py into the page: title and prompt in the lesson
list, hints, model answer and explanation, and the grader spec (with starter code).
usage: python3 spec_sync.py page.html 1.1c 1.2c ...   (idempotent)"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODS = []
for name in ("b4_practice", "b5_practice"):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, "specs", name + ".py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    MODS.append(m)


def find(eid):
    return next(m for m in MODS if eid in m.META)


def main(path, eids):
    s = open(path, encoding="utf-8").read()
    m = re.search(r"var PRACTICE=(.*?);\n(?=function L\()", s, flags=re.S)
    P = json.loads(m.group(1))
    t = '<script type="application/json" id="pycc-content">'
    a = s.index(t) + len(t); b = s.index("</script>", a)
    c = json.loads(s[a:b])
    for eid in eids:
        b4 = find(eid)
        meta = b4.META[eid]; lid = meta["lesson"]
        rows = [r for r in P[lid] if r[2] == eid]
        assert rows, f"{eid} is not in the lesson list"
        rows[0][0], rows[0][1] = meta["title"], meta["prompt"]
        c["lessons"][lid]["exercises"][eid] = {"hints": meta["hints"], "lang": "python",
                                               "solution": b4.SOLUTIONS[eid], "explain": meta["explain"]}
        c["grade"][eid] = b4.SPECS[eid]
    s = s[:a] + json.dumps(c, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + s[b:]
    m = re.search(r"var PRACTICE=(.*?);\n(?=function L\()", s, flags=re.S)
    s = s[:m.start(1)] + json.dumps(P, ensure_ascii=False).replace("</", "<\\/") + s[m.end(1):]
    open(path, "w", encoding="utf-8").write(s)
    print("synced:", ", ".join(eids))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
