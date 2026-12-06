"""Weekly chapter challenges for Track 1, chapters 1 to 11: one bigger exercise per chapter that mixes
the chapter's lessons. Each uses only what that chapter and the ones before it teach."""

SOLUTIONS, SPECS, BAD, META = {}, {}, {}, {}


def TAIL(stdin, *want):
    return (
        "WRAP = 'import builtins as _bi\\n_real_input = _bi.input\\ndef input(prompt=\\'\\'):\\n    return _real_input(str(prompt) + \\'\\\\n\\' if prompt else \\'\\')\\n'\n"
        f"want = {list(want)!r}\n"
        f"clean = rerun(stdin={stdin!r}, source=WRAP + code)\n"
        "lines = [l.rstrip() for l in clean.rstrip().split('\\n')] if clean.strip() else []\n"
        "last_lines = lines[-len(want):]\n"
        "assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')\n"
    )


def case(name, stdin, *want):
    return {"name": name, "stdin": stdin, "check": TAIL(stdin, *want)}


def ex(lid, title, prompt, solution, cases, bad, hints, explain, starter="", main=True):
    eid = lid + "x"
    SOLUTIONS[eid] = solution
    SPECS[eid] = {
        "main": main,
        "starter": starter,
        "cases": [
            c if isinstance(c, dict) and "check" in c and "name" in c else {"name": c[0], "check": c[1]}
            for c in cases
        ],
    }
    BAD[eid] = bad
    META[eid] = {
        "lesson": lid,
        "chapter": lid.split(".")[0],
        "title": "Weekly challenge: " + title,
        "prompt": prompt,
        "hints": hints,
        "explain": explain,
    }


# ---------------------------------------------------------------- chapter 1
ex(
    "1.6",
    "How long is the drive?",
    "This challenge mixes chapter 1: input, int(), // and %, and printing several values.\n\n"
    "Write a program that reads a distance in kilometres and an average speed in km/h, then prints how long the drive takes "
    "in whole hours and minutes (drop any leftover seconds).\n\n"
    "Input: two lines, the distance and the speed, both whole numbers.\n\n"
    "Output: one line in exactly this form: 2 h 30 min\n\n"
    "Examples:\n- 150 and 60 print 2 h 30 min\n- 100 and 100 print 1 h 0 min\n\n"
    "Edge cases: a short trip, 5 km at 60 km/h, prints 0 h 5 min.",
    'distance = int(input("Distance (km): "))\nspeed = int(input("Speed (km/h): "))\nminutes = distance * 60 // speed\nprint(minutes // 60, "h", minutes % 60, "min")\n',
    [
        case("150 km at 60", "150\n60\n", "2 h 30 min"),
        case("100 km at 100", "100\n100\n", "1 h 0 min"),
        case("5 km at 60", "5\n60\n", "0 h 5 min"),
        case("200 km at 90", "200\n90\n", "2 h 13 min"),
    ],
    [
        'distance = int(input())\nspeed = int(input())\nhours = distance / speed\nprint(hours, "h", 0, "min")\n',
        'distance = int(input())\nspeed = int(input())\nminutes = distance * 60 // speed\nprint(minutes // 60, "h", minutes // 60 % 60, "min")\n',
    ],
    [
        "Work in minutes first: the trip takes distance * 60 / speed minutes.",
        "Use // so you keep whole minutes only.",
        "Then split the minutes the same way as lesson 1.2: minutes // 60 hours, minutes % 60 left over.",
    ],
    "Converting to the smallest unit first, then splitting with // and %, is the pattern from lesson 1.2's making-change example. "
    "Dividing hours directly gives 2.5, which you would still have to turn into 30 minutes.",
)

# ---------------------------------------------------------------- chapter 2
ex(
    "2.6",
    "Top three scores",
    "This challenge mixes chapter 2: lists, sorting, slicing and indexing.\n\n"
    "Write a program that reads five whole-number scores, one per line, then prints the three highest from highest to lowest, "
    "and then the lowest score.\n\n"
    "Input: five lines, each a whole number.\n\n"
    "Output: two lines: the top three as a list, then lowest: and the lowest score.\n\n"
    "Examples:\n- 40, 90, 12, 85, 70 print [90, 85, 70] and lowest: 12\n\n"
    "Edge cases: equal scores both count, so 5, 5, 5, 1, 9 print [9, 5, 5] and lowest: 1.",
    'scores = []\nscores.append(int(input()))\nscores.append(int(input()))\nscores.append(int(input()))\nscores.append(int(input()))\nscores.append(int(input()))\nscores.sort()\nprint(scores[::-1][:3])\nprint("lowest:", scores[0])\n',
    [
        case("Mixed scores", "40\n90\n12\n85\n70\n", "[90, 85, 70]", "lowest: 12"),
        case("Ties", "5\n5\n5\n1\n9\n", "[9, 5, 5]", "lowest: 1"),
        case("Already sorted", "1\n2\n3\n4\n5\n", "[5, 4, 3]", "lowest: 1"),
    ],
    [
        'scores = [int(input()) for _ in range(5)]\nscores.sort()\nprint(scores[-3:])\nprint("lowest:", scores[0])\n',
        'scores = [input() for _ in range(5)]\nscores.sort()\nprint(scores[::-1][:3])\nprint("lowest:", scores[0])\n',
    ],
    [
        "Read each score with int(input()) and append it to a list.",
        "After scores.sort() the smallest is at index 0 and the largest at the end.",
        "scores[::-1] reverses the list; then [:3] takes the first three.",
    ],
    "Sorting once answers both questions: the end of the list holds the top scores and index 0 the lowest. "
    'Forgetting int() sorts the scores as text, so "9" would beat "85".',
    starter="# Read five scores into a list, then print the top three and the lowest.\nscores = []\n",
)

# ---------------------------------------------------------------- chapter 3
ex(
    "3.5",
    "A receipt line",
    "This challenge mixes chapter 3: string methods and format specifications.\n\n"
    "Write a program that reads an item name and a price, then prints one tidy receipt line.\n\n"
    "Specification:\n- Remove spaces around the name and give each word a capital first letter.\n"
    "- The name is left-aligned in a field 12 characters wide.\n- The price follows, right-aligned in a field 8 characters wide, with 2 decimals.\n\n"
    "Input: two lines, the name and the price (it may have decimals).\n\n"
    "Output: the receipt line, for example Green Tea       3.50\n\n"
    'Examples:\n- "  green tea " and 3.5 print Green Tea       3.50\n- "jam" and 12 print Jam            12.00\n\n'
    "Edge cases: the price always shows two decimals, even for whole numbers.",
    'name = input("Item: ").strip().title()\nprice = float(input("Price: "))\nprint(f"{name:<12}{price:>8.2f}")\n',
    [
        case("Spaces and lower case", "  green tea \n3.5\n", "Green Tea       3.50"),
        case("Whole price", "jam\n12\n", "Jam            12.00"),
        case("Big price", "COFFEE BEANS\n149.99\n", "Coffee Beans  149.99"),
    ],
    [
        'name = input().title()\nprice = float(input())\nprint(f"{name:<12}{price:>8.2f}")\n',
        'name = input().strip().title()\nprice = float(input())\nprint(f"{name:<12}{price:>8}")\n',
    ],
    [
        "strip() removes the outer spaces and title() capitalises each word.",
        "In an f-string, {name:<12} pads the name on the right to 12 characters.",
        "{price:>8.2f} right-aligns the price in 8 characters with two decimals.",
    ],
    "Cleaning first and formatting last keeps the two jobs apart. Without strip(), the leading spaces would push the whole line right; "
    "without .2f, 12.0 would print instead of 12.00.",
)

# ---------------------------------------------------------------- chapter 4
ex(
    "4.3",
    "Order from the menu",
    "This challenge mixes chapter 4: dictionaries, get() with a default, and formatting with a dictionary.\n\n"
    "The starter defines a menu of prices. Write the rest of a program that reads an item and a quantity, then prints the order line.\n\n"
    "Specification:\n- Ignore spaces around the item and its case.\n- An item that is not on the menu costs 0.\n"
    '- Print the line with this template and format_map(): "{qty} x {item} = {total:.2f}"\n\n'
    "Input: two lines, the item and the quantity (a whole number).\n\n"
    "Output: one line, for example 3 x tea = 7.50\n\n"
    'Examples:\n- " Tea" and 3 print 3 x tea = 7.50\n- "cake" and 2 print 2 x cake = 8.00\n\n'
    'Edge cases: "pizza" and 1 print 1 x pizza = 0.00.',
    'menu = {"tea": 2.5, "coffee": 3.0, "cake": 4.0}\nitem = input("Item: ").strip().lower()\nqty = int(input("Quantity: "))\norder = {"qty": qty, "item": item, "total": qty * menu.get(item, 0)}\nprint("{qty} x {item} = {total:.2f}".format_map(order))\n',
    [
        case("Tea with spaces", " Tea\n3\n", "3 x tea = 7.50"),
        case("Cake", "cake\n2\n", "2 x cake = 8.00"),
        case("Not on the menu", "pizza\n1\n", "1 x pizza = 0.00"),
        {
            "name": "Uses format_map",
            "stdin": "tea\n1\n",
            "check": "assert 'format_map' in code, 'Print the line with format_map()'",
        },
    ],
    [
        'menu = {"tea": 2.5, "coffee": 3.0, "cake": 4.0}\nitem = input().strip().lower()\nqty = int(input())\norder = {"qty": qty, "item": item, "total": qty * menu[item]}\nprint("{qty} x {item} = {total:.2f}".format_map(order))\n',
        'menu = {"tea": 2.5, "coffee": 3.0, "cake": 4.0}\nitem = input().strip()\nqty = int(input())\norder = {"qty": qty, "item": item, "total": qty * menu.get(item, 0)}\nprint("{qty} x {item} = {total:.2f}".format_map(order))\n',
    ],
    [
        'Clean the item with strip() and lower() so " Tea" finds "tea".',
        "menu.get(item, 0) returns 0 instead of raising KeyError.",
        "Put qty, item and total in a dictionary, then call format_map on the template.",
    ],
    "get() with a default is the dictionary's built-in answer to missing keys: menu[item] would stop the program with KeyError for pizza. "
    "format_map fills the template's names straight from the dictionary.",
    starter='menu = {"tea": 2.5, "coffee": 3.0, "cake": 4.0}\n\n# Your turn: read the item and the quantity, then print the order line.\n',
)

# ---------------------------------------------------------------- chapter 5
ex(
    "5.7",
    "Number summary",
    "This challenge mixes chapter 5: while loops, if statements, break and a comprehension.\n\n"
    "Write a program that reads whole numbers, one per line, until an empty line, then prints a summary.\n\n"
    "Output: four lines: count:, total:, largest: and even: followed by a list of the even numbers in the order typed.\n\n"
    "Examples:\n- 3, 8, 9, 2 then an empty line print count: 4, total: 22, largest: 9, even: [8, 2]\n\n"
    "Edge cases: an empty line straight away prints only no numbers. Negative numbers count too.",
    'numbers = []\nwhile True:\n    line = input()\n    if line == "":\n        break\n    numbers.append(int(line))\nif not numbers:\n    print("no numbers")\nelse:\n    print("count:", len(numbers))\n    print("total:", sum(numbers))\n    print("largest:", max(numbers))\n    print("even:", [n for n in numbers if n % 2 == 0])\n',
    [
        case("Four numbers", "3\n8\n9\n2\n\n", "count: 4", "total: 22", "largest: 9", "even: [8, 2]"),
        case("No numbers", "\n", "no numbers"),
        case("Negatives", "-4\n-7\n\n", "count: 2", "total: -11", "largest: -4", "even: [-4]"),
    ],
    [
        'numbers = []\nwhile True:\n    line = input()\n    if line == "":\n        break\n    numbers.append(int(line))\nprint("count:", len(numbers))\nprint("total:", sum(numbers))\nprint("largest:", max(numbers) if numbers else 0)\nprint("even:", [n for n in numbers if n % 2 == 0])\n',
        'numbers = []\nwhile True:\n    line = input()\n    if line == "":\n        break\n    numbers.append(int(line))\nif not numbers:\n    print("no numbers")\nelse:\n    print("count:", len(numbers))\n    print("total:", sum(numbers))\n    print("largest:", 0 if not numbers else sorted(numbers)[0])\n    print("even:", [n for n in numbers if n % 2 == 0])\n',
    ],
    [
        "Loop with while True and break when input() returns an empty string.",
        "Collect the numbers in a list; len, sum and max then do most of the work.",
        "[n for n in numbers if n % 2 == 0] keeps the even ones. Check for an empty list before calling max().",
    ],
    "Collecting first and summarising after keeps the loop tiny. The empty case needs its own branch because max() of an empty list raises ValueError.",
)

# ---------------------------------------------------------------- chapter 6
ex(
    "6.6",
    "The most common words",
    "This challenge mixes chapter 6: a function with a default argument, a dictionary of counts, and sorted() with a key.\n\n"
    "Write top_words(text, n=3) that returns the n most common words in text as a list of (word, count) tuples.\n\n"
    "Specification:\n- Words are separated by whitespace; compare them in lower case.\n- Remove the characters .,!? from both ends of each word, and skip words that end up empty.\n"
    "- Sort by count, highest first; for equal counts, alphabetically.\n\n"
    'Examples:\n- top_words("the cat and the hat. The end!") returns [("the", 3), ("and", 1), ("cat", 1)]\n- top_words("b a b a c", 2) returns [("a", 2), ("b", 2)]\n\n'
    "Edge cases: an empty text returns []; n larger than the number of words returns them all.",
    'def top_words(text, n=3):\n    """Return the n most common words as (word, count) tuples."""\n    counts = {}\n    for word in text.lower().split():\n        word = word.strip(".,!?")\n        if word:\n            counts[word] = counts.get(word, 0) + 1\n    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))\n    return ranked[:n]\n',
    [
        (
            "Default n",
            "assert top_words('the cat and the hat. The end!') == [('the', 3), ('and', 1), ('cat', 1)], top_words('the cat and the hat. The end!')",
        ),
        ("Ties are alphabetical", "assert top_words('b a b a c', 2) == [('a', 2), ('b', 2)]"),
        ("Empty text", "assert top_words('') == [] and top_words('?! ...') == []"),
        ("n larger than the words", "assert top_words('one two', 10) == [('one', 1), ('two', 1)]"),
    ],
    [
        'def top_words(text, n=3):\n    counts = {}\n    for word in text.split():\n        word = word.strip(".,!?")\n        if word:\n            counts[word] = counts.get(word, 0) + 1\n    return sorted(counts.items(), key=lambda p: (-p[1], p[0]))[:n]\n',
        'def top_words(text, n=3):\n    counts = {}\n    for word in text.lower().split():\n        word = word.strip(".,!?")\n        if word:\n            counts[word] = counts.get(word, 0) + 1\n    return sorted(counts.items(), key=lambda p: p[1], reverse=True)[:n]\n',
    ],
    [
        "Count with a dictionary: counts[word] = counts.get(word, 0) + 1.",
        'word.strip(".,!?") removes those characters from both ends only.',
        "sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])) sorts by count descending, then word ascending.",
    ],
    "A key that returns a tuple sorts by its first item, then breaks ties with the second. Negating the count gives highest-first "
    "without reverse=True, which would also reverse the alphabetical tie-break.",
    starter='def top_words(text, n=3):\n    """Return the n most common words as (word, count) tuples."""\n    pass\n',
    main=False,
)

# ---------------------------------------------------------------- chapter 7
ex(
    "7.5",
    "Accounts with a savings subclass",
    "This challenge mixes chapter 7: a class with methods, an attribute set in a method, and a subclass.\n\n"
    "Write a class Account and a subclass Savings.\n\n"
    "Specification:\n- Account(owner) starts with a balance of 0. balance() returns it.\n- deposit(amount) adds the amount.\n"
    "- withdraw(amount) takes the amount out and returns True, but if the balance is too small it changes nothing and returns False.\n"
    "- Savings(owner, rate) is an Account that also has add_interest(), which adds balance * rate, rounded to 2 decimals.\n\n"
    'Examples:\n- a = Account("Ada"); a.deposit(50); a.withdraw(20) returns True and a.balance() is 30\n- s = Savings("Bo", 0.05); s.deposit(200); s.add_interest() leaves s.balance() at 210.0\n\n'
    "Edge cases: withdrawing more than the balance returns False; a Savings is also an Account (isinstance).",
    "class Account:\n    def __init__(self, owner):\n        self.owner = owner\n        self._balance = 0\n\n    def balance(self):\n        return self._balance\n\n    def deposit(self, amount):\n        self._balance += amount\n\n    def withdraw(self, amount):\n        if amount > self._balance:\n            return False\n        self._balance -= amount\n        return True\n\n\nclass Savings(Account):\n    def __init__(self, owner, rate):\n        Account.__init__(self, owner)\n        self.rate = rate\n\n    def add_interest(self):\n        self._balance = round(self._balance + self._balance * self.rate, 2)\n",
    [
        (
            "Deposit and withdraw",
            "a = Account('Ada')\na.deposit(50)\nassert a.withdraw(20) is True\nassert a.balance() == 30",
        ),
        (
            "Too large a withdrawal",
            "a = Account('Ada')\na.deposit(10)\nassert a.withdraw(25) is False, 'withdraw should return False'\nassert a.balance() == 10, 'A refused withdrawal changes nothing'",
        ),
        (
            "Interest",
            "s = Savings('Bo', 0.05)\ns.deposit(200)\ns.add_interest()\nassert s.balance() == 210.0, s.balance()",
        ),
        (
            "Is an Account",
            "s = Savings('Bo', 0.1)\nassert isinstance(s, Account) and s.owner == 'Bo'\ns.deposit(5)\nassert s.withdraw(5) and s.balance() == 0",
        ),
    ],
    [
        "class Account:\n    def __init__(self, owner):\n        self.owner = owner\n        self.b = 0\n    def balance(self):\n        return self.b\n    def deposit(self, amount):\n        self.b += amount\n    def withdraw(self, amount):\n        self.b -= amount\n        return self.b >= 0\nclass Savings(Account):\n    def __init__(self, owner, rate):\n        Account.__init__(self, owner)\n        self.rate = rate\n    def add_interest(self):\n        self.b = round(self.b * (1 + self.rate), 2)\n",
        "class Account:\n    def __init__(self, owner):\n        self.owner = owner\n        self.b = 0\n    def balance(self):\n        return self.b\n    def deposit(self, amount):\n        self.b += amount\n    def withdraw(self, amount):\n        if amount > self.b:\n            return False\n        self.b -= amount\n        return True\nclass Savings:\n    def __init__(self, owner, rate):\n        self.owner = owner\n        self.rate = rate\n        self.b = 0\n    def balance(self):\n        return self.b\n    def deposit(self, amount):\n        self.b += amount\n    def add_interest(self):\n        self.b = round(self.b * (1 + self.rate), 2)\n",
    ],
    [
        "Store the balance on self in __init__ and change it in the methods.",
        "In withdraw, check first and return False before changing anything.",
        "class Savings(Account): inherits everything; its __init__ calls Account.__init__(self, owner) and then stores the rate.",
    ],
    "Checking before changing keeps the account consistent: a refused withdrawal leaves no trace. The subclass only adds what is new, "
    "so deposit and withdraw come for free and a Savings passes isinstance(s, Account).",
    starter="class Account:\n    pass\n\n\nclass Savings(Account):\n    pass\n",
    main=False,
)

# ---------------------------------------------------------------- chapter 8
ex(
    "8.4",
    "An average that survives bad data",
    "This challenge mixes chapter 8: catching an exception, raising your own, and else.\n\n"
    "Write safe_average(items) that averages the items that can be turned into numbers and skips the rest.\n\n"
    "Specification:\n- Convert each item with float(); skip any item that raises ValueError.\n- Return the average of the good values, rounded to 2 decimals.\n"
    '- If no item is a number, raise ValueError with the message "no valid numbers".\n\n'
    'Examples:\n- safe_average(["3", "x", "4.5", ""]) returns 3.75\n- safe_average([10, "20"]) returns 15.0\n\n'
    'Edge cases: safe_average([]) and safe_average(["n/a"]) raise ValueError("no valid numbers").',
    'def safe_average(items):\n    """Average the items that are numbers; raise ValueError if there are none."""\n    good = []\n    for item in items:\n        try:\n            value = float(item)\n        except ValueError:\n            continue\n        else:\n            good.append(value)\n    if not good:\n        raise ValueError("no valid numbers")\n    return round(sum(good) / len(good), 2)\n',
    [
        ("Skips bad items", "assert safe_average(['3', 'x', '4.5', '']) == 3.75"),
        ("Numbers and text", "assert safe_average([10, '20']) == 15.0"),
        (
            "Nothing valid",
            "try:\n    safe_average(['n/a'])\nexcept ValueError as e:\n    assert str(e) == 'no valid numbers', str(e)\nelse:\n    raise AssertionError('Expected ValueError for no valid numbers')",
        ),
        (
            "Empty list",
            "try:\n    safe_average([])\nexcept ValueError as e:\n    assert str(e) == 'no valid numbers', 'Raise ValueError(\"no valid numbers\"), not ' + repr(e)\nelse:\n    raise AssertionError('Expected ValueError for an empty list')",
        ),
    ],
    [
        "def safe_average(items):\n    good = []\n    for item in items:\n        try:\n            good.append(float(item))\n        except ValueError:\n            pass\n    return round(sum(good) / len(good), 2)\n",
        'def safe_average(items):\n    good = []\n    for item in items:\n        try:\n            good.append(float(item))\n        except ValueError:\n            return 0\n    if not good:\n        raise ValueError("no valid numbers")\n    return round(sum(good) / len(good), 2)\n',
    ],
    [
        "Put only float(item) inside try, and catch ValueError.",
        "In the except branch use continue to skip the item.",
        'After the loop, if the list of good values is empty, raise ValueError("no valid numbers").',
    ],
    "Keeping the try block to the one risky call means you only catch the error you expect. Without the final check, an empty list "
    "would crash with ZeroDivisionError, which says nothing useful about the real problem.",
    starter='def safe_average(items):\n    """Average the items that are numbers; raise ValueError if there are none."""\n    pass\n',
    main=False,
)

# ---------------------------------------------------------------- chapter 9
ex(
    "9.6",
    "A playlist that acts like a sequence",
    "This challenge mixes chapter 9: a constructor, item access, a property and a generator.\n\n"
    "Write a class Playlist built from a list of (title, seconds) tuples.\n\n"
    "Specification:\n- len(p) is the number of songs, and p[i] returns the title at index i.\n"
    "- Looping over p yields the titles in order (write __iter__ as a generator).\n"
    '- The property duration returns the total length as a string m:ss, for example "7:05".\n\n'
    'Examples:\n- p = Playlist([("Intro", 65), ("Song", 360)]): len(p) is 2, p[1] is "Song", list(p) is ["Intro", "Song"], p.duration is "7:05"\n\n'
    'Edge cases: an empty playlist has duration "0:00"; p[-1] works like a list.',
    'class Playlist:\n    def __init__(self, songs):\n        self.songs = list(songs)\n\n    def __len__(self):\n        return len(self.songs)\n\n    def __getitem__(self, index):\n        return self.songs[index][0]\n\n    def __iter__(self):\n        for title, seconds in self.songs:\n            yield title\n\n    @property\n    def duration(self):\n        total = sum(seconds for title, seconds in self.songs)\n        return f"{total // 60}:{total % 60:02d}"\n',
    [
        (
            "Length and indexing",
            "p = Playlist([('Intro', 65), ('Song', 360)])\nassert len(p) == 2 and p[1] == 'Song' and p[-1] == 'Song'",
        ),
        (
            "Looping",
            "p = Playlist([('Intro', 65), ('Song', 360)])\nassert list(p) == ['Intro', 'Song']\nassert list(p) == ['Intro', 'Song'], 'Looping twice should work'",
        ),
        ("Duration", "p = Playlist([('Intro', 65), ('Song', 360)])\nassert p.duration == '7:05', p.duration"),
        ("Empty", "assert Playlist([]).duration == '0:00' and len(Playlist([])) == 0"),
        (
            "duration is a property",
            "assert isinstance(Playlist.__dict__.get('duration'), property), 'Make duration a @property'",
        ),
    ],
    [
        'class Playlist:\n    def __init__(self, songs):\n        self.songs = list(songs)\n    def __len__(self):\n        return len(self.songs)\n    def __getitem__(self, i):\n        return self.songs[i][0]\n    def __iter__(self):\n        for t, s in self.songs:\n            yield t\n    @property\n    def duration(self):\n        total = sum(s for t, s in self.songs)\n        return f"{total // 60}:{total % 60}"\n',
        'class Playlist:\n    def __init__(self, songs):\n        self.songs = list(songs)\n        self.it = iter([t for t, s in self.songs])\n    def __len__(self):\n        return len(self.songs)\n    def __getitem__(self, i):\n        return self.songs[i][0]\n    def __iter__(self):\n        return self.it\n    @property\n    def duration(self):\n        total = sum(s for t, s in self.songs)\n        return f"{total // 60}:{total % 60:02d}"\n',
    ],
    [
        "__len__ and __getitem__ just hand the work to the list of songs.",
        "A generator __iter__ loops over the songs and yields each title; it starts fresh on every loop.",
        "In duration, split the total seconds with // 60 and % 60, and format the seconds with :02d.",
    ],
    "A generator method gives a new iterator each time you loop, so the playlist can be looped twice. Returning one stored iterator "
    "would be empty the second time. :02d pads 5 seconds to 05.",
    starter="class Playlist:\n    def __init__(self, songs):\n        self.songs = list(songs)\n",
    main=False,
)

# ---------------------------------------------------------------- chapter 10
ex(
    "10.7",
    "Count the log levels",
    "This challenge mixes chapter 10: a regular expression and a sorted summary.\n\n"
    "Write level_counts(lines) that counts log lines by level.\n\n"
    "Specification:\n- A log line starts with a level in square brackets made of capital letters, like [ERROR] disk full.\n"
    "- Lines that do not start that way are ignored.\n- Return a dictionary of level: count, with its keys in alphabetical order.\n\n"
    'Examples:\n- level_counts(["[INFO] up", "[ERROR] disk", "[INFO] ok", "no level"]) returns {"ERROR": 1, "INFO": 2}\n\n'
    'Edge cases: "x [WARN] late" does not count (the level must come first); an empty list returns {}.',
    'import re\n\nLEVEL = re.compile(r"^\\[([A-Z]+)\\]")\n\n\ndef level_counts(lines):\n    """Count log lines by their [LEVEL] prefix."""\n    counts = {}\n    for line in lines:\n        m = LEVEL.match(line)\n        if m:\n            level = m.group(1)\n            counts[level] = counts.get(level, 0) + 1\n    return dict(sorted(counts.items()))\n',
    [
        (
            "Counts levels",
            "assert level_counts(['[INFO] up', '[ERROR] disk', '[INFO] ok', 'no level']) == {'ERROR': 1, 'INFO': 2}",
        ),
        (
            "Sorted keys",
            "assert list(level_counts(['[WARN] a', '[DEBUG] b', '[ERROR] c'])) == ['DEBUG', 'ERROR', 'WARN'], 'Keys should be in alphabetical order'",
        ),
        ("Level must come first", "assert level_counts(['x [WARN] late', '[warn] lower']) == {}"),
        ("Empty", "assert level_counts([]) == {}"),
    ],
    [
        'import re\ndef level_counts(lines):\n    counts = {}\n    for line in lines:\n        m = re.search(r"\\[([A-Z]+)\\]", line)\n        if m:\n            counts[m.group(1)] = counts.get(m.group(1), 0) + 1\n    return dict(sorted(counts.items()))\n',
        'import re\ndef level_counts(lines):\n    counts = {}\n    for line in lines:\n        m = re.match(r"\\[([A-Z]+)\\]", line)\n        if m:\n            counts[m.group(1)] = counts.get(m.group(1), 0) + 1\n    return counts\n',
    ],
    [
        'Square brackets are special in a pattern, so escape them: r"\\[([A-Z]+)\\]".',
        "re.match only matches at the start of the string; re.search looks anywhere.",
        "dict(sorted(counts.items())) builds a new dictionary with the keys in order.",
    ],
    "match() anchors at the start, which is exactly the rule here; search() would also count levels in the middle of a line. "
    "Dictionaries keep insertion order, so building one from sorted items gives sorted keys.",
    starter='import re\n\n\ndef level_counts(lines):\n    """Count log lines by their [LEVEL] prefix."""\n    pass\n',
    main=False,
)

# ---------------------------------------------------------------- chapter 11
ex(
    "11.3",
    "Totals from a file, report to a file",
    "This challenge mixes chapter 11: reading a file line by line, with, and writing a file.\n\n"
    "Write totals(path) and write_report(totals_dict, out_path).\n\n"
    "Specification:\n- Each line of the input file is name,amount. Skip blank lines and lines starting with #.\n"
    "- totals returns a dictionary of name: total amount (as a float), adding up repeated names.\n"
    "- write_report writes one line per name, in alphabetical order, in the form name: 12.50 (two decimals).\n- Use with for every file, and UTF-8.\n\n"
    'Examples:\n- a file with ana,10 / bo,2.5 / ana,5 gives {"ana": 15.0, "bo": 2.5}, and the report is ana: 15.00 then bo: 2.50\n\n'
    "Edge cases: spaces around names and amounts are ignored; an empty file gives {} and an empty report.",
    'def totals(path):\n    """Sum the amounts per name in a file of name,amount lines."""\n    result = {}\n    with open(path, encoding="utf-8") as f:\n        for line in f:\n            line = line.strip()\n            if not line or line.startswith("#"):\n                continue\n            name, amount = line.split(",")\n            name = name.strip()\n            result[name] = result.get(name, 0.0) + float(amount)\n    return result\n\n\ndef write_report(totals_dict, out_path):\n    """Write name: total lines in alphabetical order."""\n    with open(out_path, "w", encoding="utf-8") as f:\n        for name in sorted(totals_dict):\n            f.write(f"{name}: {totals_dict[name]:.2f}\\n")\n',
    [
        (
            "Totals",
            "open('in.txt', 'w', encoding='utf-8').write('ana,10\\nbo,2.5\\nana,5\\n')\nassert totals('in.txt') == {'ana': 15.0, 'bo': 2.5}, totals('in.txt')",
        ),
        (
            "Skips comments and blanks",
            "open('in2.txt', 'w', encoding='utf-8').write('# name,amount\\n\\n ana , 1.25 \\n')\nassert totals('in2.txt') == {'ana': 1.25}",
        ),
        (
            "Report",
            "write_report({'bo': 2.5, 'ana': 15.0}, 'out.txt')\nassert open('out.txt', encoding='utf-8').read() == 'ana: 15.00\\nbo: 2.50\\n', repr(open('out.txt', encoding='utf-8').read())",
        ),
        (
            "Empty",
            "open('e.txt', 'w', encoding='utf-8').write('')\nassert totals('e.txt') == {}\nwrite_report({}, 'e_out.txt')\nassert open('e_out.txt', encoding='utf-8').read() == ''",
        ),
        ("Uses with", "assert code.count('with open') >= 2, 'Open both files with a with statement'"),
    ],
    [
        'def totals(path):\n    result = {}\n    with open(path, encoding="utf-8") as f:\n        for line in f:\n            name, amount = line.strip().split(",")\n            result[name.strip()] = float(amount)\n    return result\ndef write_report(t, out_path):\n    with open(out_path, "w", encoding="utf-8") as f:\n        for name in sorted(t):\n            f.write(f"{name}: {t[name]:.2f}\\n")\n',
        'def totals(path):\n    result = {}\n    with open(path, encoding="utf-8") as f:\n        for line in f:\n            line = line.strip()\n            if not line or line.startswith("#"):\n                continue\n            name, amount = line.split(",")\n            result[name.strip()] = result.get(name.strip(), 0.0) + float(amount)\n    return result\ndef write_report(t, out_path):\n    with open(out_path, "w", encoding="utf-8") as f:\n        for name in t:\n            f.write(f"{name}: {t[name]}\\n")\n',
    ],
    [
        "Loop over the open file; strip each line and continue past blank or # lines.",
        'line.split(",") gives the name and the amount; float() accepts surrounding spaces.',
        "For the report, loop over sorted(totals_dict) and write an f-string with :.2f and a newline.",
    ],
    "Reading line by line with with keeps memory flat and closes the file even if a line is malformed. Adding to result.get(name, 0.0) "
    "is what merges repeated names; assigning would keep only the last amount.",
    starter="def totals(path):\n    pass\n\n\ndef write_report(totals_dict, out_path):\n    pass\n",
    main=False,
)
