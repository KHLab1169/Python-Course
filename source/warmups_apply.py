"""Put every warm-up from specs/b4_practice.py (ids ending in w) into the page, just before its
lesson's practice problem: the lesson list, hints and model answer, and the grader spec.
usage: python3 warmups_apply.py page.html   (idempotent; needs warmup_apply.py's explicit practice ids)"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b4", os.path.join(HERE, "specs/b4_practice.py"))
b4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b4)


def main(path):
    s = open(path, encoding="utf-8").read()
    assert 'id:e[2]||id+"abcd"[i]' in s, "run warmup_apply.py first (explicit practice ids)"
    m = re.search(r"var PRACTICE=(.*?);\n(?=function L\()", s, flags=re.S)
    P = json.loads(m.group(1))
    t = '<script type="application/json" id="pycc-content">'
    a = s.index(t) + len(t); b = s.index("</script>", a)
    c = json.loads(s[a:b])
    done = []
    for eid, meta in b4.META.items():
        if not eid.endswith("w"):
            continue
        lid = meta["lesson"]
        rows = [e for e in P[lid] if e[2] != eid]
        at = next((k for k, e in enumerate(rows) if e[2] == lid + "c"), len(rows))
        rows.insert(at, [meta["title"], meta["prompt"], eid])
        P[lid] = rows
        c["lessons"][lid]["exercises"][eid] = {"hints": meta["hints"], "lang": "python",
                                               "solution": b4.SOLUTIONS[eid], "explain": meta["explain"]}
        c["grade"][eid] = b4.SPECS[eid]
        done.append(eid)
    s = s[:a] + json.dumps(c, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + s[b:]
    m = re.search(r"var PRACTICE=(.*?);\n(?=function L\()", s, flags=re.S)
    s = s[:m.start(1)] + json.dumps(P, ensure_ascii=False).replace("</", "<\\/") + s[m.end(1):]
    open(path, "w", encoding="utf-8").write(s)
    print("warm-ups applied:", ", ".join(done))


if __name__ == "__main__":
    main(sys.argv[1])
