"""Refactoring exercises for Track 1: the starter works but is written the long way. Keep the tests
passing and clean it up; a static case runs the course's own idiom checker on the code."""

import os

SOLUTIONS, SPECS, BAD, META = {}, {}, {}, {}
_HERE = os.path.dirname(os.path.abspath(__file__))
# The course's own idiom checker, which the "Cleaned up" case runs on the learner's code.
_PRO = open(os.path.join(_HERE, "..", "..", "page", "py", "pro_notes.py"), encoding="utf-8").read()


def CLEAN(rules):
    return (
        "_pg = {}\nexec(" + repr(_PRO) + ", _pg)\n"
        "_left = [n for n in _pg['pro_notes'](code) if n['rule'] in " + repr(list(rules)) + "]\n"
        "assert not _left, 'Still to clean up: ' + '; '.join('line %d: %s' % (n['line'], n['title']) for n in _left)\n"
    )


def TAIL(stdin, *want):
    return (
        "WRAP = 'import builtins as _bi\\n_real_input = _bi.input\\ndef input(prompt=\\'\\'):\\n    return _real_input(str(prompt) + \\'\\\\n\\' if prompt else \\'\\')\\n'\n"
        f"want = {list(want)!r}\n"
        f"clean = rerun(stdin={stdin!r}, source=WRAP + code)\n"
        "lines = [l.rstrip() for l in clean.rstrip().split('\\n')] if clean.strip() else []\n"
        "assert lines[-len(want):] == want, 'The last lines printed should be: ' + ' / '.join(want) + '. Yours: ' + (' / '.join(lines[-len(want):]) or '(nothing)')\n"
    )


def rf(lid, title, prompt, messy, clean, cases, rules, hints, explain, main=False, bad=()):
    eid = lid + "r"
    SOLUTIONS[eid] = clean
    cs = []
    for c in cases:
        cs.append(c if isinstance(c, dict) else {"name": c[0], "check": c[1]})
    cs.append({"name": "Cleaned up", "static": True, "check": CLEAN(rules)})
    SPECS[eid] = {"main": main, "starter": messy, "cases": cs}
    BAD[eid] = [messy] + list(bad)
    META[eid] = {
        "lesson": lid,
        "title": "Refactor: " + title,
        "prompt": prompt,
        "hints": hints,
        "explain": explain,
    }


rf(
    "5.7",
    "Tidy a scores summary",
    "This program works and its tests pass. Make it read the way an experienced Python developer would write it, "
    "without changing what it prints.\n\n"
    "Clean up:\n- Build the passed list with a comprehension.\n- Count with len() (or +=), not count = count + 1.\n- Check for an empty list with if not passed, not len(passed) == 0.\n\n"
    "The tests check the output stays the same, and a last check reads your code for those patterns.",
    'scores = []\nwhile True:\n    line = input()\n    if line == "":\n        break\n    scores.append(int(line))\npassed = []\nfor s in scores:\n    if s >= 50:\n        passed.append(s)\ncount = 0\nfor s in passed:\n    count = count + 1\nif len(passed) == 0:\n    print("none passed")\nelse:\n    print("passed:", passed)\n    print("count:", count)\n',
    'scores = []\nwhile True:\n    line = input()\n    if not line:\n        break\n    scores.append(int(line))\npassed = [s for s in scores if s >= 50]\nif not passed:\n    print("none passed")\nelse:\n    print("passed:", passed)\n    print("count:", len(passed))\n',
    [
        {
            "name": "Some pass",
            "stdin": "40\n90\n55\n\n",
            "check": TAIL("40\n90\n55\n\n", "passed: [90, 55]", "count: 2"),
        },
        {"name": "None pass", "stdin": "10\n\n", "check": TAIL("10\n\n", "none passed")},
    ],
    ["comp", "aug", "truthy"],
    [
        "[s for s in scores if s >= 50] replaces the empty list, the loop and the if.",
        "len(passed) is the count, so the counting loop can go.",
        "An empty list is false: if not passed: reads as 'if nothing passed'.",
    ],
    "Each change removes a step the reader had to simulate in their head. The comprehension states the rule in one line, "
    "len() replaces a loop, and if not passed says what it means.",
    main=True,
)

rf(
    "6.6",
    "Tidy a word counter",
    "This function works and its tests pass. Make it read the way an experienced Python developer would write it, "
    "without changing what it returns.\n\n"
    "Clean up:\n- Count with get() and a default.\n- Build each line with an f-string, not + and str().\n- Don't write report = report + ...\n\n"
    "The tests check the result stays the same, and a last check reads your code for those patterns.",
    'def word_report(text):\n    counts = {}\n    for word in text.lower().split():\n        if word in counts:\n            counts[word] += 1\n        else:\n            counts[word] = 1\n    report = ""\n    for word in sorted(counts):\n        report = report + word + ": " + str(counts[word]) + "\\n"\n    return report.strip()\n',
    'def word_report(text):\n    counts = {}\n    for word in text.lower().split():\n        counts[word] = counts.get(word, 0) + 1\n    return "\\n".join(f"{word}: {n}" for word, n in sorted(counts.items()))\n',
    [
        ("Counts", "assert word_report('b a B') == 'a: 1\\nb: 2', repr(word_report('b a B'))"),
        ("Empty", "assert word_report('') == ''"),
    ],
    ["countget", "fstr", "aug"],
    [
        "counts[word] = counts.get(word, 0) + 1 replaces the four-line if/else.",
        "sorted(counts.items()) gives (word, n) pairs in word order.",
        '"\\n".join(f"{word}: {n}" for word, n in ...) builds the whole report in one go.',
    ],
    "get() with a default is the dictionary's own answer to missing keys. join builds the string once instead of copying it on every line, "
    "and the f-string shows the line's shape at a glance.",
)

rf(
    "7.5",
    "Tidy an inventory class",
    "This class works and its tests pass. Make it read the way an experienced Python developer would write it, "
    "without changing how it behaves.\n\n"
    "Clean up:\n- add: use get() with a default instead of the if/else.\n- has: return the condition itself.\n"
    "- report: a comprehension over items(), with f-strings.\n\n"
    "The tests check the behaviour stays the same, and a last check reads your code for those patterns.",
    'class Inventory:\n    def __init__(self):\n        self.items = {}\n\n    def add(self, name, qty):\n        if name in self.items:\n            self.items[name] += qty\n        else:\n            self.items[name] = qty\n\n    def has(self, name):\n        if name in self.items and self.items[name] > 0:\n            return True\n        else:\n            return False\n\n    def report(self):\n        lines = []\n        for name in self.items:\n            lines.append(name + " x" + str(self.items[name]))\n        return lines\n',
    'class Inventory:\n    def __init__(self):\n        self.items = {}\n\n    def add(self, name, qty):\n        self.items[name] = self.items.get(name, 0) + qty\n\n    def has(self, name):\n        return self.items.get(name, 0) > 0\n\n    def report(self):\n        return [f"{name} x{qty}" for name, qty in self.items.items()]\n',
    [
        (
            "Adding",
            "inv = Inventory()\ninv.add('apple', 2)\ninv.add('apple', 3)\ninv.add('fig', 0)\nassert inv.report() == ['apple x5', 'fig x0'], inv.report()",
        ),
        (
            "has",
            "inv = Inventory()\ninv.add('fig', 0)\ninv.add('pear', 1)\nassert inv.has('pear') is True and inv.has('fig') is False and inv.has('kiwi') is False",
        ),
    ],
    ["countget", "retbool", "comp", "fstr", "items"],
    [
        "self.items[name] = self.items.get(name, 0) + qty works whether or not the name is there yet.",
        "has can be one line: return self.items.get(name, 0) > 0.",
        'report: [f"{name} x{qty}" for name, qty in self.items.items()].',
    ],
    "Every method shrinks to the one idea it carries. Returning the comparison itself means there is no True/False branch to get backwards, "
    "and items() gives the name and quantity together without a second lookup.",
)

rf(
    "9.6",
    "Tidy a stats function",
    "This function works and its tests pass. Make it read the way an experienced Python developer would write it, "
    "without changing what it returns.\n\n"
    "Clean up:\n- Add up the scores with sum(), not a loop.\n- Unpack the best pair in one line instead of best[0] and best[1].\n\n"
    "The tests check the result stays the same, and a last check reads your code for those patterns.",
    "def stats(pairs):\n    total = 0\n    for pair in pairs:\n        total += pair[1]\n    best = pairs[0]\n    for pair in pairs:\n        if pair[1] > best[1]:\n            best = pair\n    name = best[0]\n    score = best[1]\n    return name, score, total, round(total / len(pairs), 1)\n",
    "def stats(pairs):\n    total = sum(score for _, score in pairs)\n    name, score = max(pairs, key=lambda pair: pair[1])\n    return name, score, total, round(total / len(pairs), 1)\n",
    [
        ("Stats", "assert stats([('ana', 70), ('bo', 95), ('cy', 80)]) == ('bo', 95, 245, 81.7)"),
        ("Ties keep the first", "assert stats([('a', 5), ('b', 5)]) == ('a', 5, 10, 5.0)"),
    ],
    ["sumloop", "unpack"],
    [
        "sum(score for _, score in pairs) adds the second item of every pair.",
        "max(pairs, key=lambda pair: pair[1]) returns the first pair with the highest score.",
        "name, score = ... unpacks the pair in one line.",
    ],
    "sum() and max(key=...) replace two loops whose only job was bookkeeping. max keeps the first of equal scores, just like the loop's > did.",
)

rf(
    "10.7",
    "Tidy a log filter",
    "This function works and its tests pass. Make it read the way an experienced Python developer would write it, "
    "without changing what it returns.\n\n"
    "Clean up:\n- Test the level with in and a tuple, not a chain of ==.\n- Join the two nested ifs into one with and.\n\n"
    "The tests check the result stays the same, and a last check reads your code for those patterns.",
    'def alerts(lines):\n    found = []\n    for line in lines:\n        level = line.split()[0]\n        if level == "ERROR" or level == "CRITICAL" or level == "FATAL":\n            if not line.endswith("(ignored)"):\n                found.append(line)\n    return found\n',
    'def alerts(lines):\n    found = []\n    for line in lines:\n        level = line.split()[0]\n        if level in ("ERROR", "CRITICAL", "FATAL") and not line.endswith("(ignored)"):\n            found.append(line)\n    return found\n',
    [
        (
            "Filters",
            "lines = ['INFO up', 'ERROR disk full', 'FATAL boom (ignored)', 'CRITICAL heat', 'WARN slow']\nassert alerts(lines) == ['ERROR disk full', 'CRITICAL heat'], alerts(lines)",
        ),
        ("Nothing to report", "assert alerts(['INFO a']) == [] and alerts([]) == []"),
    ],
    ["inchain", "nestedif"],
    [
        'level in ("ERROR", "CRITICAL", "FATAL") replaces the three comparisons.',
        "An if whose only statement is another if (with no else) is one if joined with and.",
        "The loop and the append can stay; only the condition changes.",
    ],
    "A tuple of allowed values reads like the rule it is and is easy to extend. Joining the ifs removes a level of indentation without changing the logic.",
)

rf(
    "11.3",
    "Tidy a file reader",
    "This function works and its tests pass. Make it read the way an experienced Python developer would write it, "
    "without changing what it returns.\n\n"
    "Clean up:\n- Open the file with with, so it is closed for you.\n- Collect the names and join them, instead of adding to a string and cutting the last comma off.\n\n"
    "The tests check the result stays the same, and a last check reads your code for those patterns.",
    'def read_names(path):\n    f = open(path, encoding="utf-8")\n    result = ""\n    for line in f:\n        line = line.strip()\n        if line:\n            result += line.title() + ", "\n    f.close()\n    return result[:-2]\n',
    'def read_names(path):\n    with open(path, encoding="utf-8") as f:\n        names = [line.strip().title() for line in f if line.strip()]\n    return ", ".join(names)\n',
    [
        (
            "Names",
            "open('n.txt', 'w', encoding='utf-8').write('ada lovelace\\n\\n  grace hopper \\n')\nassert read_names('n.txt') == 'Ada Lovelace, Grace Hopper', read_names('n.txt')",
        ),
        ("Empty file", "open('e.txt', 'w', encoding='utf-8').write('')\nassert read_names('e.txt') == ''"),
    ],
    ["withopen", "join"],
    [
        'with open(path, encoding="utf-8") as f: closes the file even if something fails halfway.',
        "A comprehension with an if collects the stripped, non-empty names.",
        '", ".join(names) puts the commas only between names, so nothing needs cutting off.',
    ],
    "with removes the close() you could forget, and join removes the trailing-comma hack. Both are the standard shapes for these two jobs.",
)
