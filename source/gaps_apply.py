"""Fix exercises that relied on something not yet taught, or taught long before (found by gap_audit.py).
- 2.6a and 4.3c: model answers no longer use loops, which arrive in chapter 5
- reminder hints that point back to the lesson where an older tool was taught
usage: python3 gaps_apply.py page.html   (idempotent)"""
import json, sys

SOL = {
 "2.6a": '''points = [(0, 0), (3, 4), (-2, 5)]   # a list holding three (x, y) tuples

# Print each point by its position (loops, which do this for you, come in chapter 5)
print(points[0])
print(points[1])
print(points[2])

print(points[1][0])    # the x of the second point: 3

# The line that tries to change a tuple, now a comment so the program runs:
# points[1][0] = 10
# TypeError: 'tuple' object does not support item assignment
# Tuples cannot be changed once made. To move a point, replace the whole tuple.
''',
 "4.3c": '''counts = {}

fruit = input("Fruit: ")
counts[fruit] = counts.get(fruit, 0) + 1
fruit = input("Fruit: ")
counts[fruit] = counts.get(fruit, 0) + 1
fruit = input("Fruit: ")
counts[fruit] = counts.get(fruit, 0) + 1
fruit = input("Fruit: ")
counts[fruit] = counts.get(fruit, 0) + 1

print(counts)
# Chapter 5 shows how a loop repeats those two lines for you.
''',
}
HINT_EDITS = {   # (exercise, hint index, old text, new text)
 ("2.6c", 2): ("** 0.5 takes a square root.", "** 0.5 takes a square root, and round(value, 2) keeps two decimals (lesson 1.3)."),
 ("5.7b", 0): ("sentence.split() gives you a list of the words.", "sentence.split() gives you a list of the words (string methods, lesson 4.1)."),
 ("5.7c", 0): ("input().split() gives the pieces; int() turns each into a number.", "input().split() gives the pieces (lesson 4.1); int() turns each into a number."),
 ("6.1c", 0): ("split() with no argument handles any amount of whitespace and returns [] for a blank string.", "split() (lesson 4.1) with no argument handles any amount of whitespace and returns [] for a blank string."),
 ("6.1c", 2): ('"".join(...) glues the pieces together; join of nothing is "".', '"".join(...) glues the pieces together (lesson 4.3); join of nothing is "".'),
 ("7.4a", 1): ("A rectangle's area is width * height; a circle's is math.pi * radius ** 2.", "A rectangle's area is width * height; a circle's is math.pi * radius ** 2 (math.pi needs import math, from lesson 5.1; the starter has it)."),
}
EXPLAIN_ADD = {"4.3c": " Repeating the two lines four times is fine here; loops in chapter 5 make it shorter."}


def lesson(eid):
    return eid.rstrip("abcdw")


def main(path):
    s = open(path, encoding="utf-8").read()
    t = '<script type="application/json" id="pycc-content">'
    a = s.index(t) + len(t)
    b = s.index("</script>", a)
    c = json.loads(s[a:b])
    for eid, sol in SOL.items():
        c["lessons"][lesson(eid)]["exercises"][eid]["solution"] = sol
    for (eid, k), (old, new) in HINT_EDITS.items():
        h = c["lessons"][lesson(eid)]["exercises"][eid]["hints"]
        if h[k] == old:
            h[k] = new
        assert h[k] == new, (eid, k, h[k])
    for eid, add in EXPLAIN_ADD.items():
        x = c["lessons"][lesson(eid)]["exercises"][eid]
        if add not in x["explain"]:
            x["explain"] = x["explain"].rstrip() + add
    s = s[:a] + json.dumps(c, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + s[b:]
    open(path, "w", encoding="utf-8").write(s)
    print("gap fixes applied to", path)


if __name__ == "__main__":
    main(sys.argv[1])
