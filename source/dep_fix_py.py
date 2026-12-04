"""Dependency fixes for the Python course: content that used something before its lesson.

Rewrites worked examples, quick checks, quiz questions and a/b practice problems in the page so they
use only what has been taught by then; outputs are produced by running the new code. Practice
problems with specs (b5_practice.py) are fixed there and synced. usage: python3 dep_fix_py.py page.html
"""
import json, os, re, subprocess, sys, tempfile, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = sys.argv[1]
s = open(PAGE, encoding="utf-8").read()
T = '<script type="application/json" id="pycc-content">'
A = s.index(T) + len(T); B = s.index("</script>", A)
C = json.loads(s[A:B])


def run(code):
    """stdout of code, plus a short traceback ending if it raises (as the page shows it)."""
    d = tempfile.mkdtemp()
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=d)
    out = p.stdout
    if p.returncode:
        last = [l for l in p.stderr.strip().split("\n") if l.strip()][-1]
        out += "Traceback (most recent call last):\n  ...\n" + last + "\n"
    return out.rstrip("\n")


def ex(lid, n):
    return C["deep"][lid]["examples"][n - 2]


def set_ex(lid, n, code, note=None, check=None, title=None, output=None):
    x = ex(lid, n)
    x["code"] = code
    x["output"] = run(code) if output is None else output
    if note is not None: x["note"] = note
    if check is not None: x["check"] = check
    if title is not None: x["title"] = title
    if check and check.get("kind") in ("predict", "pick"):
        right = re.sub(r"^`|`$", "", check["options"][check["answer"]])
        assert right in x["output"].split("\n"), (lid, n, right, x["output"])


def exer(lid, eid, **kw):
    C["lessons"][lid]["exercises"][eid].update(kw)


def lprompt(lid, k, title, prompt):
    """Change the k-th a/b practice entry in the lesson list source: L("lid",...,[[title,prompt],...])."""
    global s
    m = re.search(r'\n L\("' + re.escape(lid) + r'",.*\n', s)
    line = m.group(0)
    i = line.index(",[[")
    arr = json.loads(line[i + 1:line.rindex("]") + 1])
    arr[k] = [title, prompt]
    new = line[:i + 1] + json.dumps(arr, ensure_ascii=False) + line[line.rindex("]") + 1:]
    s = s.replace(line, new, 1)


sp = importlib.util.spec_from_file_location("b4", os.path.join(HERE, "specs/b4_practice.py"))
b4 = importlib.util.module_from_spec(sp); sp.loader.exec_module(b4)
case = b4.case

# ------------------------------------------------------------------ chapter 1
h = C["deep"]["1.3"]["how"]
R13 = "`round(x, 2)` rounds a number to two decimal places, which is handy for money: `round(7.6499, 2)` is `7.65`."
if R13 not in h: h.append(R13)

# ------------------------------------------------------------------ chapter 2
set_ex("2.4", 3, '''>>> a = [1, 2, 3]
>>> b = a
>>> b[0] = 99
>>> a
[99, 2, 3]
>>> c = a[:]
>>> c[0] = 1
>>> a, c
([99, 2, 3], [1, 2, 3])
>>> letters = list("cat")
>>> letters[0] = "b"
>>> letters
['b', 'a', 't']''',
       note="`b = a` gives the same list a second name, so changing an item through `b` shows up in `a`. `a[:]` makes a separate copy, so changing `c` leaves `a` alone. The last lines change a word by turning it into a list of letters.",
       check={"kind": "concept", "q": "`a = [1, 2]`, `b = a`, `c = a[:]`, then `a[0] = 9`. What is `(b, c)`?",
              "options": ["`([9, 2], [9, 2])`", "`([1, 2], [1, 2])`", "`([1, 2], [9, 2])`", "`([9, 2], [1, 2])`"], "answer": 3,
              "explain": "`b` is a second name for the same list, so it sees the change. `c` is a copy made before the change."}, output="")
exer("2.4", "2.4b",
     solution='letters = list("pyhton")      # [\'p\', \'y\', \'h\', \'t\', \'o\', \'n\']\nprint(letters)\n\nletters[2:4] = ["t", "h"]      # replace positions 2 and 3 in the right order\nprint(letters)\n',
     hints=['list("pyhton") gives a list of six single letters.', "The h and t at positions 2 and 3 are in the wrong order; assign a new two-item list to that slice.", "Print the list after the change: it should read p, y, t, h, o, n."],
     explain="Strings cannot be changed in place, so the usual trick is to turn the string into a list and change the list. Slice assignment fixes both letters at once. Lesson 3.4 shows join, which glues the letters back into one string.")
C["grade"]["2.4b"]["starter"] = "letters = list('pyhton')\n# Swap the two misplaced letters with one slice assignment, then print the list\n"
C["grade"]["2.4b"]["cases"][0] = {"name": "Prints the fixed list", "stdin": None,
                                   "check": "assert \"['p', 'y', 't', 'h', 'o', 'n']\" in out, 'Print the fixed list of letters'"}
lprompt("2.4", 1, "Fix the letters", "Turn the string 'pyhton' into a list of letters, swap the two misplaced letters with one slice assignment so it reads p, y, t, h, o, n, and print the list.")

# ------------------------------------------------------------------ chapter 3
set_ex("3.3", 2, '''print(f"{'Item':<15}{'Price':>8}")
print("-" * 23)
print(f"{'Coffee':<15}{3.5:>8.2f}")
print(f"{'Croissant':<15}{2.25:>8.2f}")
print(f"{'Orange juice':<15}{4.75:>8.2f}")
print("-" * 23)
print(f"{'Total':<15}{3.5 + 2.25 + 4.75:>8.2f}")''',
       note="Every row uses the same widths, so the columns line up whatever the item names are. Text is left-aligned and prices right-aligned with two decimals, the way a receipt looks. (Chapter 5's loops will print rows like these from a list.)")
set_ex("3.5", 2, '''raw = "  YES\\n"
answer = raw.strip().lower()
print(repr(raw), "->", repr(answer), "agreed:", answer in ("yes", "y"))

raw = " y "
answer = raw.strip().lower()
print(repr(raw), "->", repr(answer), "agreed:", answer in ("yes", "y"))

raw = "maybe"
answer = raw.strip().lower()
print(repr(raw), "->", repr(answer), "agreed:", answer in ("yes", "y"))''',
       note="`strip().lower()` turns every variant of yes into the same text before comparing, and `in` checks it against the accepted answers. `repr` shows each raw value with its hidden spaces and newline, which makes the cleaning visible.",
       check={"kind": "predict", "q": "Each answer goes through `strip().lower()` and is checked with `in (\"yes\", \"y\")`. What is the first line?",
              "options": ["`'  YES\\n' -> 'yes' agreed: True`", "`'  YES\\n' -> 'YES' agreed: False`", "`'  YES\\n' -> '  yes\\n' agreed: False`"], "answer": 0,
              "explain": "After `strip()` the spaces and newline are gone, and `lower()` turns \"YES\" into \"yes\", which is one of the accepted answers."})

# ------------------------------------------------------------------ chapter 4
exer("4.1", "4.1a",
     solution="# A dictionary maps each name (the key) to a phone number (the value)\nphone_book = {\n    'Alice': '514-555-0101',\n    'Bob': '514-555-0177',\n    'Chloe': '438-555-0142',\n}\n\n# Ask for a name and remove any spaces typed around it\nname = input('Whose number do you want? ').strip()\n\n# get gives the number, or the message when the name is not a key\nprint(phone_book.get(name, 'Sorry, I have no number for ' + name))\n\n# Sample run:\n# Whose number do you want? Bob\n# 514-555-0177\n",
     hints=["Write the dictionary with names as keys and phone numbers as values: {'Alice': '514-555-0101', ...}.", "phone_book[name] would crash with a KeyError for a missing name. phone_book.get(name, default) gives default instead.", "print(phone_book.get(name, 'Sorry, I have no number for ' + name))."],
     explain="Looking up a key that is not in the dictionary with [] raises KeyError and stops the program; get with a default avoids the crash in one line. A common mistake is capitalisation: 'bob' and 'Bob' are different keys.")
exer("4.1", "4.1b",
     solution="word = input('Type a word: ').lower()\n\n# Each vowel is a key; the string method count gives its value\nvowels = {\n    'a': word.count('a'),\n    'e': word.count('e'),\n    'i': word.count('i'),\n    'o': word.count('o'),\n    'u': word.count('u'),\n}\nprint(vowels)\n\n# Sample run:\n# Type a word: banana\n# {'a': 3, 'e': 0, 'i': 0, 'o': 0, 'u': 0}\n",
     hints=["Make the word lower case first, so 'A' and 'a' count as the same letter.", "word.count('a') gives how many times 'a' appears in the word.", "Build the dictionary with one key per vowel: {'a': word.count('a'), 'e': ..., ...} and print it."],
     explain="The keys are the vowels and the values are their counts, so one print shows them all. The dictionary keeps the order the keys were written in. Lesson 4.3 and chapter 5 show how to count every letter, whatever the word.")
C["grade"]["4.1b"]["starter"] = "# Count each vowel in a word with the string method count, and store the counts in a dictionary\n"
C["grade"]["4.1b"]["cases"] = [case("banana", "banana\n", "{'a': 3, 'e': 0, 'i': 0, 'o': 0, 'u': 0}"),
                               case("mississippi", "mississippi\n", "{'a': 0, 'e': 0, 'i': 4, 'o': 0, 'u': 0}"),
                               case("Capital letters count too", "Education\n", "{'a': 1, 'e': 1, 'i': 1, 'o': 1, 'u': 1}")]
lprompt("4.1", 1, "Vowel count", "Read a word and print a dictionary of how many times each vowel appears in it: {'a': ..., 'e': ..., 'i': ..., 'o': ..., 'u': ...}. Use the string method count and treat capitals like small letters.")
set_ex("4.2", 2, '''template = "{name:<8} owes ${amount:>7.2f}  (due {due})"

ada = {"name": "Ada", "amount": 120.5, "due": "Dec 1"}
ben = {"name": "Ben", "amount": 9.99, "due": "Nov 25", "note": "paid half"}
cy = {"name": "Cy", "amount": 1500, "due": "Jan 10"}

print(template.format_map(ada))
print(template.format_map(ben))
print(template.format_map(cy))''',
       note="The template is written once, with widths and decimals, and each record fills it in. Ben's extra \"note\" key is simply ignored because the template never asks for it.")
set_ex("4.3", 2, '''by_person = {}
by_person.setdefault("Ada", []).append("tea")
by_person.setdefault("Ben", []).append("coffee")
by_person.setdefault("Ada", []).append("scone")
print(by_person)
print(list(by_person.items()))
print("Ada:", ", ".join(by_person["Ada"]))

stock = {"tea": 10, "coffee": 4}
print("scones left:", stock.get("scone", 0))''',
       note="`setdefault(person, [])` gives the existing list for that person, or creates an empty one and stores it, so `append` always has a list to work on. `items()` gives each key with its value. `get` with a default answers \"how many?\" without a KeyError.",
       check={"kind": "predict", "q": "Ada orders tea, Ben coffee, then Ada a scone, each added with `setdefault(person, []).append(item)`. What does `print(by_person)` show?",
              "options": ["`{'Ada': ['tea', 'scone'], 'Ben': ['coffee']}`", "`{'Ada': ['scone'], 'Ben': ['coffee']}`", "`{'Ada': ['tea'], 'Ben': ['coffee'], 'Ada': ['scone']}`"], "answer": 0,
              "explain": "`setdefault` returns Ada's existing list the second time, so both items end up in it. A key appears only once in a dictionary."})

# ------------------------------------------------------------------ chapter 5
set_ex("5.1", 2, '''print("2026", "11", "20", sep="-")
print("Ada", "Lovelace", 1815, sep=",")
print("Loading", end="")
print(".", end="")
print(".", end="")
print(".", end="")
print(" done")
print(1, 2, 3, 4, 5, sep=" < ")
print("A", "B", "C", sep="")''',
       note="`sep` builds a date, a CSV line and a chain of numbers. The loading dots stay on one line because `end=\"\"` stops the newline; the final `print(\" done\")` finishes it.")
set_ex("5.3", 2, '''score = 84

if score >= 90:
    print(score, "A")
elif score >= 80:
    print(score, "B")
elif score >= 70:
    print(score, "C")
else:
    print(score, "needs work")''',
       title="Grading with elif in the right order",
       note="Only the first true branch runs, so 84 stops at \"B\" even though it is also at least 70. If the checks were in the opposite order (`score >= 70` first), every passing score would get a C. Try changing the score to 95, 70 and 52.")
set_ex("5.3", 3, '''name = "   "
if name.strip():
    print(f"Hello, {name}!")
else:
    print("You didn't type a name.")

cart = []
print("Cart:", "empty" if not cart else f"{len(cart)} items")
cart.append("tea")
print("Cart:", "empty" if not cart else f"{len(cart)} items")

age = 17
if age >= 13:
    if age < 18:
        print("teenager")''',
       note="An empty string is falsy, and `strip()` turns a string of spaces into an empty one, so it counts as \"no name\". The conditional expression chooses between two texts in one line. The last part shows a nested `if`; `13 <= age < 18` would say the same thing more briefly (5.4).")
for q in C["quiz"]["c2"]:
    if q["id"] == "c2-02":
        q["code"] = "s = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]\nprint(s[2:8:3])"
for q in C["quiz"]["c4"]:
    if q["id"] == "c4-04":
        q.update(code='counts = {}\ncounts["a"] = counts.get("a", 0) + 1\ncounts["b"] = counts.get("b", 0) + 1\ncounts["a"] = counts.get("a", 0) + 1\nprint(counts)',
                 options=["An error", "{'a': 1, 'b': 1}", "{'a': 2, 'b': 1}", "{'ab': 1}"], answer=[2],
                 explain="get(\"a\", 0) gives 0 the first time and 1 the second, so a ends at 2 and b at 1. No KeyError, because get has a default.")

# ------------------------------------------------------------------ chapter 6
ex("6.1", 3)["check"].update(q="Given `def is_even(n): return n % 2 == 0`, what does `is_even(7)` return?")
old62 = dict(ex("6.2", 3))
set_ex("6.2", 3, '''def with_tax(prices, rate):
    """Return a new list; the caller's list is left alone."""
    return [round(p * (1 + rate), 2) for p in prices]

def apply_tax(prices, rate):
    """Change the caller's list in place."""
    for i in range(len(prices)):
        prices[i] = round(prices[i] * (1 + rate), 2)

original = [10, 20]
print(with_tax(original, 0.15), original)
apply_tax(original, 0.15)
print(original)''',
       title="Returning a new list, or changing the caller's list",
       note="`with_tax` builds and returns a new list, so `original` is untouched. `apply_tax` changes the items of the list it was given, and that list is the caller's own, so the change shows up outside. Both are useful; say in the docstring which one a function does.",
       check={"kind": "predict", "q": "`apply_tax(original, 0.15)` changes each item of the list it receives. What does the last `print(original)` show?",
              "options": ["`[11.5, 23.0]`", "`[10, 20]`", "`None`"], "answer": 0,
              "explain": "The parameter and `original` are two names for the same list, so changing its items through the parameter changes the caller's list."})
ex63 = C["deep"]["6.3"]["examples"]
if not any(x.get("title", "").startswith("Defaults are made once") for x in ex63):
    moved = dict(old62)
    moved["title"] = "Defaults are made once: the mutable default trap"
    moved["code"] = moved["code"].replace('def with_tax(prices, rate=0.15):\n    """Return a new list; the caller\'s list is left alone."""\n    return [round(p * (1 + rate), 2) for p in prices]\n\noriginal = [10, 20]\nprint(with_tax(original), original)\n\n', "")
    moved["output"] = run(moved["code"])
    moved["note"] = "`add_bad` keeps reusing the single default list created when the `def` ran, so the second call still contains \"a\" (both prints show the same list). `add_good` uses `None` as the default and makes a new list on each call."
    ex63.append(moved)
set_ex("6.3", 3, '''>>> def connect(host, port=80, timeout=5, secure=False):
...     return f"{host}:{port} timeout={timeout} secure={secure}"
...
>>> connect("example.com")
'example.com:80 timeout=5 secure=False'
>>> connect("example.com", 443, secure=True)
'example.com:443 timeout=5 secure=True'
>>> connect("example.com", secure=True, port=8443)
'example.com:8443 timeout=5 secure=True'
>>> connect("example.com", 443, 10, True, "extra")
Traceback (most recent call last):
  ...
TypeError: connect() takes from 1 to 4 positional arguments but 5 were given
>>> connect(port=8080, "example.com")
Traceback (most recent call last):
  ...
SyntaxError: positional argument follows keyword argument (<stdin>, line 1)''',
       title="Keyword arguments and calling mistakes",
       note="Named arguments can come in any order and skip the ones whose default is fine. Passing more values than there are parameters is a TypeError. The last call puts a positional argument after a keyword one, which is a SyntaxError before the function even runs.",
       check={"kind": "concept", "q": "Given `def connect(host, port=80, timeout=5)`, which call is valid?",
              "options": ["`connect(\"example.com\", timeout=10)`", "`connect(port=443, \"example.com\")`", "`connect(timeout=10)`", "`connect(\"example.com\", 443, 10, 5)`"], "answer": 0,
              "explain": "Named arguments can skip `port`. Positional arguments can't follow keyword ones, `host` has no default so it is required, and four values are one too many."}, output="")
ex("6.4", 3)["check"].update(q="With `box = (2, 3, 4)` and `volume(length, width, height)` returning their product, what does `volume(*box)` give?")
set_ex("6.5", 2, '''rate = 0.15                      # global: readable everywhere

def with_tax(price):
    total = price * (1 + rate)   # total is local; rate is read from the global scope
    return round(total, 2)

print(with_tax(100))

counter = 0
def broken_increment():
    counter = counter + 1        # counter is local here, so reading it fails
    return counter

# Calling broken_increment() would stop the program with:
# UnboundLocalError: cannot access local variable 'counter' where it is not associated with a value

def increment(value):
    return value + 1             # the clean fix: pass in, return out

counter = increment(counter)
print(counter)''',
       note="Reading `rate` works. Assigning `counter` inside `broken_increment` makes it local, so the read on the right side would fail with an UnboundLocalError (uncomment a call to see it). Passing the value in and returning the new one avoids `global` entirely.")
exer("6.5", "6.5b",
     solution="score = 0\n\ndef add_points_broken(points):\n    # Assigning to score makes it local to this function, so reading it first fails\n    score = score + points\n    return score\n\n# add_points_broken(10)   # uncomment to see: UnboundLocalError\n\n# Fixed: pass the current value in and return the new one\ndef add_points(current, points):\n    return current + points\n\nscore = add_points(score, 10)\nscore = add_points(score, 5)\nprint('score is now', score)\n",
     hints=["Write a function that does score = score + points, where score is a global. Call it once and read the error, then comment the call out.", "Python sees the assignment and decides score is local to the function, so reading it on the right-hand side fails.", "Fix it by passing the current score in as a parameter and returning the new score."])
C["grade"]["6.5b"]["cases"] = [c for c in C["grade"]["6.5b"]["cases"] if c["name"] != "Shows the error"]
set_ex("6.6", 2, ex("6.6", 2)["code"].replace("if isinstance(item, int):   # a file: the base case", "if type(item) == int:       # a file: the base case"))

# ------------------------------------------------------------------ chapter 7
set_ex("7.1", 3, '''# One operation, many kinds of object
print(len("abc"), len([1, 2, 3, 4]), len(("a", "b")), len({"x": 1}))
print("banana".count("a"), [1, "a", "a"].count("a"))
print(1 + 2, "1" + "2", [1] + [2], (1,) + (2,))
print(type("abc").__name__, type([1]).__name__, type((1,)).__name__)''',
       title="One operation, many kinds of object",
       note="`len`, `count` and `+` work on strings, lists, tuples and dictionaries, and each type does the sensible thing for itself. Code that just calls `len(x)` works for all of them without asking what `x` is: that is polymorphism, and the next lesson lets your own classes join in.",
       check={"kind": "concept", "q": "What does polymorphism mean for a line like `print(len(x))`?",
              "options": ["It only works when `x` is a list.", "It works for any object that has a length, whatever its type.", "You must check the type with `type(x)` first.", "It converts `x` to a string first."], "answer": 1,
              "explain": "`len` asks the object itself how long it is, so strings, lists, tuples, dictionaries and later your own classes all work."})
set_ex("7.4", 3, ex("7.4", 3)["code"].replace("    def area(self):\n        raise NotImplementedError\n", "    def area(self):\n        return 0            # a plain Shape has no size; each subclass replaces this\n", 1))
set_ex("7.5", 2, ex("7.5", 2)["code"].replace('''try:
    Forgetful()
except TypeError as error:
    print("TypeError:", error)''', '''# Forgetful() would stop the program with:
# TypeError: Can't instantiate abstract class Forgetful without an implementation for abstract method 'send\''''),
       note="Both subclasses get `broadcast` for free and only supply `send`. A subclass that forgets `send` cannot even be created: the TypeError names the missing method (uncomment `Forgetful()` to see it).")

# ------------------------------------------------------------------ chapter 8
set_ex("8.1", 2, '''def set_volume(level):
    if not isinstance(level, int):
        raise TypeError(f"level must be a whole number, not {type(level).__name__}")
    if not 0 <= level <= 100:
        raise ValueError(f"level must be between 0 and 100, got {level}")
    return f"volume set to {level}"

print(set_volume(40))
print(set_volume(150))      # raises: the program stops here
print("this line never runs")''',
       note="Each problem gets the most fitting exception type and a message that says what was expected. The call with 150 raises a ValueError, which stops the program and shows the message; the next lesson shows how to catch it and carry on.",
       check={"kind": "pick", "q": "`set_volume(150)` is called after `set_volume(40)`. What is the last line of the output?",
              "options": ["`ValueError: level must be between 0 and 100, got 150`", "`this line never runs`", "`volume set to 150`"], "answer": 0,
              "explain": "The ValueError stops the program, so the last line is the error message and the final print never runs."})
set_ex("8.1", 3, '''class OutOfStock(Exception):
    """Raised when an order asks for more than is in stock."""

stock = {"tea": 3, "cake": 0}

def order(item, quantity):
    available = stock.get(item, 0)
    if quantity > available:
        raise OutOfStock(f"wanted {quantity} {item}, only {available} left")
    stock[item] = available - quantity
    return f"ordered {quantity} {item}"

print(OutOfStock.__mro__[1].__name__)   # its parent class
print(order("tea", 2))
print(order("cake", 1))                 # raises OutOfStock''',
       note="The name `OutOfStock` tells callers exactly what happened, and the traceback shows it with your message. It inherits from Exception, as the first line shows, so it behaves like any built-in exception, and the next lesson shows how callers catch exactly this one.")
set_ex("8.2", 2, '''answers = ["twelve", "-3", "", "7"]     # stands in for what a user types

chosen = None
for text in answers:
    print("How many tickets? " + text)
    try:
        number = int(text)
    except ValueError:
        print("  Please type digits, like 7.")
        continue
    if number <= 0:
        print("  It must be greater than zero.")
        continue
    chosen = number
    break

print("You chose", chosen)''',
       note="`int(text)` raises a ValueError for \"twelve\" and for the empty answer, and the except block moves on to the next answer. The try block holds only the conversion, so other mistakes would still show up. The list stands in for typed answers so the example runs here; in a real program use `input()` inside `while True`.")
exer("8.3", "8.3a",
     solution='def show_ratio(a, b):\n    try:\n        print(a / b)\n    except ZeroDivisionError:\n        print("Cannot divide by zero")\n    finally:\n        print("done")\n\n\nshow_ratio(6, 3)\nshow_ratio(1, 0)\n',
     hints=["Put the division inside try and print the result.", "Catch ZeroDivisionError and print a friendly message.", "Print \"done\" in finally: it runs whether the division worked or not."],
     explain="finally runs whether the try block worked, failed or raised something unexpected, so cleanup code (like closing a file, which chapter 11 shows) always happens. Here it simply proves the point by printing done every time.")
C["grade"]["8.3a"]["starter"] = "def show_ratio(a, b):\n    pass  # print a / b, a friendly message for division by zero, and 'done' in a finally block\n"
FN = "import types\nfuncs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']\nouts = []\nfor f in funcs:\n    try:\n        outs.append(capture(f, {args})[1])\n    except Exception:\n        pass\n"
C["grade"]["8.3a"]["cases"] = [
    {"name": "Prints the result and done", "stdin": None, "check": FN.format(args="6, 3") + "assert any('2.0' in o and 'done' in o for o in outs), 'show_ratio(6, 3) should print 2.0 and then done'"},
    {"name": "Prints done after division by zero", "stdin": None, "check": FN.format(args="1, 0") + "assert any('done' in o for o in outs), 'show_ratio(1, 0) should still print done'"}]
lprompt("8.3", 0, "Clean up", "Write a function that divides one number by another, prints a friendly message when the second is zero, and prints 'done' in finally whether it worked or not. Test it with 6 and 3, then with 1 and 0.")
set_ex("8.4", 3, ex("8.4", 3)["code"].replace("import warnings\nimport sys\n", "import warnings\n").replace(', file=sys.stdout)', ')'))

# ------------------------------------------------------------------ chapters 10 and 11
x = C["lessons"]["10.5"]["example"]
x["code"] = x["code"].replace('''with shelve.open("demo_shelf") as shelf:     # a dictionary saved on disk
    shelf["visits"] = shelf.get("visits", 0) + 1
    print("visits:", shelf["visits"])''', '''shelf = shelve.open("demo_shelf")    # a dictionary saved on disk
shelf["visits"] = shelf.get("visits", 0) + 1
print("visits:", shelf["visits"])
shelf.close()''')
exer("10.5", "10.5b",
     solution='import json\n\n# Scores as JSON text (chapter 11 saves text like this to a file)\ntext = \'{"Ada": 120, "Ben": 90}\'\nscores = json.loads(text)\n\nname = input("Player name: ")\npoints = int(input("Points: "))\n\n# Keep only each player\'s best score\nscores[name] = max(points, scores.get(name, 0))\n\ntext = json.dumps(scores, sort_keys=True)\nprint(text)\n\n# Sample run:\n# Player name: Cy\n# Points: 75\n# {"Ada": 120, "Ben": 90, "Cy": 75}\n',
     hints=['json.loads(text) turns JSON text into a dictionary; json.dumps(data) turns it back into text.', "Keep the best score with max(points, scores.get(name, 0)), so a missing player starts at 0.", "Print json.dumps(scores, sort_keys=True) so the names come out in order."],
     explain="JSON is plain text, which is why it is a popular way to store and send data. It only holds basic types such as dictionaries, lists, strings and numbers, and dictionary keys always come back as strings. Chapter 11 writes this text to a file so the scores survive between runs.")
C["grade"]["10.5b"]["starter"] = 'import json\n\ntext = \'{"Ada": 120, "Ben": 90}\'\n# Load the scores, ask for a name and points, keep the best score, and print the scores as JSON\n'
C["grade"]["10.5b"]["cases"] = [case("A new player", "Cy\n75\n", '{"Ada": 120, "Ben": 90, "Cy": 75}'),
                                case("A better score replaces the old one", "Ben\n150\n", '{"Ada": 120, "Ben": 150}'),
                                case("A worse score is ignored", "Ada\n10\n", '{"Ada": 120, "Ben": 90}')]
lprompt("10.5", 1, "Best scores as JSON", 'Start from the JSON text \'{"Ada": 120, "Ben": 90}\', load it with json.loads, ask for a name and points, keep each player\'s best score, and print the scores with json.dumps(scores, sort_keys=True).')
set_ex("11.1", 2, '''f = open("diary.txt", "w", encoding="utf-8")
f.write("Mon: started the Python course\\n")
f.close()

f = open("diary.txt", "a", encoding="utf-8")
f.write("Tue: finished chapter 2 ✔\\n")
f.close()

f = open("diary.txt", encoding="utf-8")
print(f.read())
f.close()

try:
    open("diary.txt", "x")
except FileExistsError:
    print("'x' mode refused: the file already exists")

f = open("diary.txt", "w", encoding="utf-8")
f.close()
f = open("diary.txt", encoding="utf-8")
print("after reopening with 'w':", repr(f.read()))
f.close()''',
       note="`\"a\"` kept Monday's line and added Tuesday's, and UTF-8 handles the tick mark. `\"x\"` protects an existing file. Simply opening with `\"w\"` emptied the diary even though nothing was written, which is why `\"w\"` deserves care. Each file is closed when we are done; the next lesson shows `with`, which does that for you.")
set_ex("11.1", 3, '''from pathlib import Path

Path("hello.txt").write_text("café\\n", encoding="utf-8")

f = open("hello.txt", encoding="utf-8")
text = f.read()
f.close()
f = open("hello.txt", "rb")
raw = f.read()
f.close()

print(repr(text), len(text))
print(raw, len(raw))
print(raw.decode("utf-8") == text)

f = open("copy.bin", "wb")
f.write(raw)
f.close()
print(Path("copy.bin").read_bytes() == raw)''')

# ------------------------------------------------------------------ projects
e = C["lessons"]["P5.1"]["exercises"]["P5.1a"]
e["solution"] = e["solution"].replace('''        while data := await reader.readline():
            lines.append(data.decode().rstrip())''', '''        while True:
            data = await reader.readline()
            if not data:
                break
            lines.append(data.decode().rstrip())''')

s = s[:A] + json.dumps(C, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + s[B:]
open(PAGE, "w", encoding="utf-8").write(s)
print("page content fixed")
