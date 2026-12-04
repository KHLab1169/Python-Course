"""Fixes from gap_audit_all.py: say what raise and functools.partial do where they appear early.
usage: python3 track23_fix.py page.html   (idempotent; also updates specs/b5_practice.py)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
HINTS = {
    ("7.2", "7.2c", 1): ("Check for a negative n before changing anything.",
                         "Check for a negative n before changing anything: raise ValueError(\"cannot add a negative amount\") stops the method with an error message. Chapter 8 explains raise in full."),
    ("7.3", "7.3c", 1): ("Validate first, then change _balance, so a refused call changes nothing.",
                         "Validate first, then change _balance, so a refused call changes nothing: raise ValueError(\"...\") stops the method before anything changes. Chapter 8 explains raise in full."),
}
PARTIAL = {
    ("P2.3", "P2.3a"): ('    handler = partial(SimpleHTTPRequestHandler, directory=".")\n',
                        '    # partial makes a new callable: SimpleHTTPRequestHandler with directory="." already filled in\n    handler = partial(SimpleHTTPRequestHandler, directory=".")\n'),
    ("P4.2", "P4.2a"): ("from functools import partial\n",
                        "from functools import partial      # partial(f, x=1) is f with x=1 already filled in\n"),
}


def main(path):
    s = open(path, encoding="utf-8").read()
    t = '<script type="application/json" id="pycc-content">'
    a = s.index(t) + len(t); b = s.index("</script>", a)
    c = json.loads(s[a:b])
    for (lid, eid, k), (old, new) in HINTS.items():
        h = c["lessons"][lid]["exercises"][eid]["hints"]
        if h[k] == old:
            h[k] = new
    for (lid, eid), (old, new) in PARTIAL.items():
        e = c["lessons"][lid]["exercises"][eid]
        if new not in e["solution"]:
            assert e["solution"].count(old) == 1, eid
            e["solution"] = e["solution"].replace(old, new, 1)
    s = s[:a] + json.dumps(c, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + s[b:]
    open(path, "w", encoding="utf-8").write(s)
    sp = os.path.join(HERE, "specs", "b5_practice.py")
    src = open(sp, encoding="utf-8").read()
    for (_, _, _), (old, new) in HINTS.items():
        q_old, q_new = json.dumps(old)[1:-1], json.dumps(new)[1:-1]
        for qo, qn in ((f'"{q_old}"', f'"{q_new}"'), (f"'{old}'", json.dumps(new))):
            src = src.replace(qo, qn)
    open(sp, "w", encoding="utf-8").write(src)
    print("track 2/3 fixes applied to", path)


if __name__ == "__main__":
    main(sys.argv[1])
