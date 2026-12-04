"""Apply the lesson 1.2 / 1.5 changes to a course page (published form, JSON content block):
- practice exercises carry explicit ids, so a warm-up can sit before 1.5c without renaming it
- warm-up 1.5w (split seconds into minutes and seconds) and level-by-level hints for 1.5c
- a worked example in lesson 1.2: making change, the same two questions asked down a ladder
usage: python3 warmup_apply.py page.html   (idempotent)"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b4", os.path.join(HERE, "specs/b4_practice.py"))
b4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b4)

COINS = '''# Make change for 297 cents with as few coins as possible
cents = 297
dollars = cents // 100      # full dollars
left = cents % 100          # what is left: 97
quarters = left // 25       # full quarters in what is left
left = left % 25            # left after the quarters
dimes = left // 10
left = left % 10
print(dollars, "dollars,", quarters, "quarters,", dimes, "dimes,", left, "cents")
'''
EXAMPLE = {"lang": "python", "title": "The same two questions, down a ladder: making change",
           "code": COINS, "stdin": "",
           "output": subprocess.run([sys.executable, "-c", COINS], capture_output=True, text=True, check=True).stdout.rstrip("\n"),
           "note": "Each step asks how many full ones fit (//) and keeps what is left (%). Only the leftover moves on to the "
                   "next, smaller coin, which is why the variable left is reused. Hours, minutes and seconds work exactly the same way.",
           "check": {"kind": "predict", "q": "What does the last line print?",
                     "options": ["`2 dollars, 3 quarters, 2 dimes, 2 cents`", "`2 dollars, 11 quarters, 29 dimes, 7 cents`",
                                 "`2 dollars, 3 quarters, 9 dimes, 7 cents`"],
                     "answer": 0,
                     "explain": "97 cents left after the dollars holds 3 quarters (75), leaving 22; 22 holds 2 dimes, leaving 2. "
                                "The second option divides the full 297 each time instead of what is left."}}

OLD_L = 'ex:exs.concat(PRACTICE[id]||[]).map(function(e,i){return {id:id+"abcd"[i],t:e[0],p:e[1]};})};'
NEW_L = 'ex:exs.concat(PRACTICE[id]||[]).map(function(e,i){return {id:e[2]||id+"abcd"[i],t:e[0],p:e[1]};})};'


def main(path):
    s = open(path, encoding="utf-8").read()
    if NEW_L not in s:
        assert OLD_L in s
        s = s.replace(OLD_L, NEW_L, 1)
    m = re.search(r"var PRACTICE=(.*?);\n(?=function L\()", s, flags=re.S)
    P = json.loads(m.group(1))
    for lid, entries in P.items():
        for e in entries:
            if len(e) == 2:
                e.append(lid + ("d" if lid == "6.6" else "c"))
    P["1.5"] = [e for e in P["1.5"] if e[2] != "1.5w"]
    w = b4.META["1.5w"]
    P["1.5"].insert(0, [w["title"], w["prompt"], "1.5w"])
    s = s[:m.start(1)] + json.dumps(P, ensure_ascii=False).replace("</", "<\\/") + s[m.end(1):]

    t = '<script type="application/json" id="pycc-content">'
    a = s.index(t) + len(t)
    b = s.index("</script>", a)
    c = json.loads(s[a:b])
    ex15 = c["lessons"]["1.5"]["exercises"]
    ex15["1.5w"] = {"hints": w["hints"], "lang": "python", "solution": b4.SOLUTIONS["1.5w"], "explain": w["explain"]}
    ex15["1.5c"]["hints"] = b4.META["1.5c"]["hints"]
    c["grade"]["1.5w"] = b4.SPECS["1.5w"]
    c["grade"]["1.5c"] = b4.SPECS["1.5c"]
    exs = [x for x in c["deep"]["1.2"]["examples"] if x.get("title") != EXAMPLE["title"]]
    exs.append(EXAMPLE)
    c["deep"]["1.2"]["examples"] = exs
    s = s[:a] + json.dumps(c, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + s[b:]
    open(path, "w", encoding="utf-8").write(s)
    print("warm-up 1.5w, 1.5c hints and the 1.2 change-making example applied to", path, "| output:", EXAMPLE["output"])


if __name__ == "__main__":
    main(sys.argv[1])
