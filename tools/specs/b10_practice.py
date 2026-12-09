"""Practice exercises for Track 1, chapters 12 to 19, written to a CS50-style specification.

The in-page Python has no windows, sockets or outside packages, so the GUI, network and web lessons
practise the part of such programs that can be tested on its own: the logic behind the buttons, the
bytes on the wire, the routing table. That is also how those programs are tested in real projects.
"""

SOLUTIONS, SPECS, BAD, META = {}, {}, {}, {}


def ex(lid, title, prompt, solution, cases, bad, hints, explain, starter, main=False):
    eid = lid + "c"
    SOLUTIONS[eid] = solution
    SPECS[eid] = {
        "main": main,
        "starter": starter,
        "cases": [{"name": n, "check": c} for n, c in cases],
    }
    BAD[eid] = bad
    META[eid] = {
        "lesson": lid,
        "title": "Practice: " + title,
        "prompt": prompt,
        "hints": hints,
        "explain": explain,
    }


def raises(call, exc, message):
    """A check that `call` raises `exc`."""
    return f"try:\n    {call}\nexcept {exc}:\n    pass\nelse:\n    raise AssertionError({message!r})"


# ---------------------------------------------------------------- chapter 12
ex(
    "12.1",
    "The logic behind a calculator's buttons",
    "A GUI program is easiest to test when the widgets only pass clicks to plain functions. Write the function a calculator's buttons would call.\n\n"
    "Specification: press(display, key) takes the text currently shown and the key pressed, and returns the new text.\n"
    '- A digit "0" to "9" is added at the end, except that a display of exactly "0" is replaced by the digit.\n'
    '- "." adds a decimal point, but only if the display has none yet.\n'
    '- "C" clears the display to "0".\n'
    '- "<" removes the last character; removing the only character gives "0".\n'
    "- Any other key leaves the display unchanged.\n\n"
    'Examples:\n- press("0", "7") returns "7"\n- press("12", "3") returns "123"\n- press("1.5", ".") returns "1.5"\n- press("8", "<") returns "0"',
    'def press(display, key):\n    """The new display text after pressing key."""\n    if key == "C":\n        return "0"\n    if key == "<":\n        return display[:-1] or "0"\n    if key == ".":\n        return display if "." in display else display + "."\n    if key in "0123456789" and len(key) == 1:\n        return key if display == "0" else display + key\n    return display\n',
    [
        (
            "Digits",
            'assert press("0", "7") == "7", "a lone 0 is replaced"\nassert press("12", "3") == "123"\nassert press("0.", "5") == "0.5", "only a display of exactly 0 is replaced"',
        ),
        (
            "One decimal point",
            'assert press("1", ".") == "1."\nassert press("1.5", ".") == "1.5"\nassert press("0", ".") == "0."',
        ),
        (
            "Clear and backspace",
            'assert press("123", "C") == "0"\nassert press("123", "<") == "12"\nassert press("8", "<") == "0"\nassert press("0", "<") == "0"',
        ),
        (
            "Other keys",
            'assert press("42", "x") == "42"\nassert press("42", "") == "42"\nassert press("42", "12") == "42"',
        ),
    ],
    [
        'def press(display, key):\n    if key == "C":\n        return "0"\n    if key == "<":\n        return display[:-1]\n    if key == ".":\n        return display if "." in display else display + "."\n    if key in "0123456789" and len(key) == 1:\n        return key if display == "0" else display + key\n    return display\n',
        'def press(display, key):\n    if key == "C":\n        return "0"\n    if key == "<":\n        return display[:-1] or "0"\n    if key == ".":\n        return display + "."\n    if key in "0123456789" and len(key) == 1:\n        return key if display == "0" else display + key\n    return display\n',
        'def press(display, key):\n    if key == "C":\n        return "0"\n    if key == "<":\n        return display[:-1] or "0"\n    if key == ".":\n        return display if "." in display else display + "."\n    if key in "0123456789":\n        return key if display == "0" else display + key\n    return display\n',
    ],
    [
        "Handle the special keys first, each with its own if and return.",
        'display[:-1] removes the last character; `or "0"` turns an empty result into "0".',
        'Check a digit with key in "0123456789" and len(key) == 1, because "" and "12" are also "in" that string.',
    ],
    'With the logic in press(), each button\'s command is one line, such as command=lambda: show(press(shown.get(), "7")), and every rule can be tested without opening a window. The len(key) == 1 check matters because the in operator on strings looks for substrings: "" and "12" are both in "0123456789".',
    'def press(display, key):\n    """The new display text after pressing key."""\n    pass\n',
)

ex(
    "12.2",
    "Undo and redo for the editor",
    "The text editor from this lesson keeps its text in a Text widget. Write the part behind the Edit menu's Undo and Redo, as a class that knows nothing about windows.\n\n"
    "Specification: class Buffer.\n"
    "- Buffer() starts with empty text; the attribute text holds the current text.\n"
    "- type(s) adds s at the end. delete(n) removes the last n characters (all of them if n is larger).\n"
    "- undo() goes back one change and returns True, or returns False if there is nothing to undo.\n"
    "- redo() repeats the last undone change and returns True, or False if there is nothing to redo.\n"
    "- Any new type or delete clears the redo history.\n\n"
    'Example: type("hello"), type(" world"), undo() leaves text "hello"; redo() brings back "hello world".',
    'class Buffer:\n    """Editor text with undo and redo."""\n\n    def __init__(self):\n        self.text = ""\n        self._undo = []\n        self._redo = []\n\n    def _change(self, new_text):\n        self._undo.append(self.text)\n        self._redo.clear()  # a new change makes the old future unreachable\n        self.text = new_text\n\n    def type(self, s):\n        self._change(self.text + s)\n\n    def delete(self, n):\n        self._change(self.text[: max(len(self.text) - n, 0)])\n\n    def undo(self):\n        if not self._undo:\n            return False\n        self._redo.append(self.text)\n        self.text = self._undo.pop()\n        return True\n\n    def redo(self):\n        if not self._redo:\n            return False\n        self._undo.append(self.text)\n        self.text = self._redo.pop()\n        return True\n',
    [
        (
            "Typing and deleting",
            'b = Buffer()\nassert b.text == ""\nb.type("hello")\nb.type(" world")\nassert b.text == "hello world"\nb.delete(6)\nassert b.text == "hello"\nb.delete(0)\nassert b.text == "hello", "deleting 0 characters changes nothing"\nb.delete(99)\nassert b.text == "", "deleting more than there is empties the text"',
        ),
        (
            "Undo steps back one change at a time",
            'b = Buffer()\nb.type("a")\nb.type("b")\nb.delete(1)\nassert b.undo() is True and b.text == "ab"\nassert b.undo() is True and b.text == "a"\nassert b.undo() is True and b.text == ""\nassert b.undo() is False and b.text == "", "nothing left to undo"',
        ),
        (
            "Redo repeats what was undone",
            'b = Buffer()\nb.type("hello")\nb.type(" world")\nb.undo()\nassert b.redo() is True and b.text == "hello world"\nassert b.redo() is False, "nothing left to redo"',
        ),
        (
            "A new change clears the redo history",
            'b = Buffer()\nb.type("one")\nb.type("two")\nb.undo()\nb.type("three")\nassert b.text == "onethree"\nassert b.redo() is False, "after a new change, the undone \'two\' is gone"\nassert b.undo() is True and b.text == "one"',
        ),
    ],
    [
        'class Buffer:\n    def __init__(self):\n        self.text = ""\n        self._undo = []\n        self._redo = []\n\n    def _change(self, new_text):\n        self._undo.append(self.text)\n        self.text = new_text\n\n    def type(self, s):\n        self._change(self.text + s)\n\n    def delete(self, n):\n        self._change(self.text[: max(len(self.text) - n, 0)])\n\n    def undo(self):\n        if not self._undo:\n            return False\n        self._redo.append(self.text)\n        self.text = self._undo.pop()\n        return True\n\n    def redo(self):\n        if not self._redo:\n            return False\n        self._undo.append(self.text)\n        self.text = self._redo.pop()\n        return True\n',
        'class Buffer:\n    def __init__(self):\n        self.text = ""\n        self._undo = []\n        self._redo = []\n\n    def _change(self, new_text):\n        self._undo.append(self.text)\n        self._redo.clear()\n        self.text = new_text\n\n    def type(self, s):\n        self._change(self.text + s)\n\n    def delete(self, n):\n        self._change(self.text[:-n])\n\n    def undo(self):\n        if not self._undo:\n            return False\n        self._redo.append(self.text)\n        self.text = self._undo.pop()\n        return True\n\n    def redo(self):\n        if not self._redo:\n            return False\n        self._undo.append(self.text)\n        self.text = self._redo.pop()\n        return True\n',
        'class Buffer:\n    def __init__(self):\n        self.text = ""\n        self._undo = []\n        self._redo = []\n\n    def _change(self, new_text):\n        self._undo.append(self.text)\n        self._redo.clear()\n        self.text = new_text\n\n    def type(self, s):\n        self._change(self.text + s)\n\n    def delete(self, n):\n        self._change(self.text[: max(len(self.text) - n, 0)])\n\n    def undo(self):\n        if not self._undo:\n            return False\n        self.text = self._undo.pop()\n        return True\n\n    def redo(self):\n        if not self._redo:\n            return False\n        self._undo.append(self.text)\n        self.text = self._redo.pop()\n        return True\n',
    ],
    [
        "Keep two lists: texts you can go back to (undo) and texts you can go forward to (redo).",
        "Every change pushes the current text onto the undo list and clears the redo list.",
        "undo moves the current text to the redo list and pops the undo list; redo does the opposite.",
    ],
    "Two stacks are the classic undo design: going back pushes onto the redo stack, going forward pushes onto the undo stack, and a new edit clears the redo stack because that future can no longer be reached. Storing whole texts is simple and fine for small documents; real editors store the changes themselves (the command pattern) so they use less memory. The slice self.text[:-n] is a trap: with n = 0 it returns an empty string instead of the whole text.",
    'class Buffer:\n    """Editor text with undo and redo."""\n\n    def __init__(self):\n        self.text = ""\n\n    def type(self, s):\n        pass\n\n    def delete(self, n):\n        pass\n\n    def undo(self):\n        pass\n\n    def redo(self):\n        pass\n',
)

# ---------------------------------------------------------------- chapter 13
BOOKS = (
    "import sqlite3\nconn = sqlite3.connect(':memory:')\n"
    "conn.execute('CREATE TABLE books (title TEXT, author TEXT, year INTEGER)')\n"
    "conn.executemany('INSERT INTO books VALUES (?, ?, ?)', [('Dune', 'Frank Herbert', 1965), "
    "('Emma', 'Jane Austen', 1815), ('Persuasion', 'Jane Austen', 1817), ('Neuromancer', 'William Gibson', 1984)])\n"
)

ex(
    "13.1",
    "A safe search",
    "Write a search over a books table that a user's text cannot break.\n\n"
    "Specification: books_by(conn, text) takes an open sqlite3 connection with a table books (title TEXT, author TEXT, year INTEGER) and returns a list of (title, year) tuples for every book whose author contains text, ignoring case, oldest first.\n"
    "- Pass the user's text to execute as a parameter (a ? placeholder), never by building the SQL string from it.\n"
    "- An empty text matches every book.\n\n"
    'Example: with the books Emma (Jane Austen, 1815), Persuasion (Jane Austen, 1817) and Dune (Frank Herbert, 1965), books_by(conn, "austen") returns [("Emma", 1815), ("Persuasion", 1817)].\n\n'
    "Hint: SQLite's LIKE ignores case for ASCII letters, and || joins strings in SQL.",
    'def books_by(conn, text):\n    """(title, year) of books whose author contains text, oldest first."""\n    rows = conn.execute(\n        "SELECT title, year FROM books WHERE author LIKE \'%\' || ? || \'%\' ORDER BY year",\n        (text,),\n    )\n    return rows.fetchall()\n',
    [
        (
            "Finds by part of the name, any case",
            BOOKS
            + 'assert books_by(conn, "austen") == [("Emma", 1815), ("Persuasion", 1817)]\nassert books_by(conn, "GIBSON") == [("Neuromancer", 1984)]',
        ),
        (
            "Oldest first",
            BOOKS
            + 'years = [y for _, y in books_by(conn, "")]\nassert years == sorted(years) and len(years) == 4, "an empty text matches every book, oldest first"',
        ),
        ("No match", BOOKS + 'assert books_by(conn, "Tolkien") == []'),
        (
            "The text cannot change the query",
            BOOKS
            + 'assert books_by(conn, "x\' OR \'1\'=\'1") == [], "a quote in the text must be treated as text, not SQL"\nassert books_by(conn, "\'; DROP TABLE books; --") == []\nassert len(books_by(conn, "")) == 4, "the table must still be there"',
        ),
        (
            "Uses a placeholder",
            'assert "?" in code, "pass the text with a ? placeholder"\nassert "f\\"" not in code and "f\'" not in code and "%s" not in code and ".format(" not in code, "do not build the SQL from the text"',
        ),
    ],
    [
        "def books_by(conn, text):\n    rows = conn.execute(f\"SELECT title, year FROM books WHERE author LIKE '%{text}%' ORDER BY year\")\n    return rows.fetchall()\n",
        "def books_by(conn, text):\n    rows = conn.execute(\"SELECT title, year FROM books WHERE author LIKE '%' || ? || '%'\", (text,))\n    return rows.fetchall()\n",
        'def books_by(conn, text):\n    rows = conn.execute("SELECT title, year FROM books WHERE author = ? ORDER BY year", (text,))\n    return rows.fetchall()\n',
    ],
    [
        "The query is SELECT title, year FROM books WHERE author LIKE ... ORDER BY year.",
        "Build the pattern inside SQL: '%' || ? || '%', and pass (text,) as the second argument to execute.",
        "fetchall() gives the list of tuples.",
    ],
    "With a placeholder the database receives the text as a value, so quotes and semicolons in it are just characters; with an f-string, the text becomes part of the SQL and a user can rewrite the query (SQL injection, still one of the most common security bugs). Building the pattern with || inside the SQL keeps the placeholder whole; building it in Python with '%' + text + '%' and passing that as the parameter is just as safe.",
    'def books_by(conn, text):\n    """(title, year) of books whose author contains text, oldest first."""\n    pass\n',
)

ex(
    "13.2",
    "Import a CSV file into a table",
    "Write the import step of a small database application: read a CSV file and load the good rows into a table.\n\n"
    "Specification: import_scores(conn, path) reads the CSV file at path, whose first line is the header name,score, and returns the number of rows inserted.\n"
    "- Create the table scores (name TEXT, score INTEGER) if it does not exist.\n"
    "- Skip a row if its name is empty after stripping spaces, or if its score is not a whole number from 0 to 100.\n"
    "- Insert all good rows in one transaction (commit once at the end) using executemany.\n\n"
    "Then best(conn) returns (name, score) of the highest score, the first name alphabetically on a tie, or None for an empty table.\n\n"
    'Example: a file with the rows ada,90 / bob,abc / cy,75 inserts 2 rows, and best(conn) returns ("ada", 90).',
    'import csv\n\n\ndef import_scores(conn, path):\n    """Load the good rows of a name,score CSV file into the scores table; return how many."""\n    conn.execute("CREATE TABLE IF NOT EXISTS scores (name TEXT, score INTEGER)")\n    good = []\n    with open(path, newline="", encoding="utf-8") as f:\n        for row in csv.DictReader(f):\n            name = (row.get("name") or "").strip()\n            raw = (row.get("score") or "").strip()\n            if not name or not raw.isdigit() or int(raw) > 100:\n                continue\n            good.append((name, int(raw)))\n    conn.executemany("INSERT INTO scores VALUES (?, ?)", good)\n    conn.commit()\n    return len(good)\n\n\ndef best(conn):\n    """(name, score) of the highest score, or None."""\n    return conn.execute("SELECT name, score FROM scores ORDER BY score DESC, name LIMIT 1").fetchone()\n',
    [
        (
            "Imports the good rows",
            "import sqlite3\nconn = sqlite3.connect(':memory:')\nopen('s.csv', 'w', encoding='utf-8').write('name,score\\nada,90\\nbob,abc\\ncy,75\\n')\nassert import_scores(conn, 's.csv') == 2\nassert sorted(conn.execute('SELECT name, score FROM scores').fetchall()) == [('ada', 90), ('cy', 75)]",
        ),
        (
            "Skips bad names and scores",
            "import sqlite3\nconn = sqlite3.connect(':memory:')\nopen('s.csv', 'w', encoding='utf-8').write('name,score\\n  ,50\\ndee,101\\neve,-3\\nfay,7.5\\ngus, 100 \\nhal,0\\n')\nassert import_scores(conn, 's.csv') == 2, 'only gus (100, spaces stripped) and hal (0) are good'\nassert sorted(conn.execute('SELECT name, score FROM scores').fetchall()) == [('gus', 100), ('hal', 0)]",
        ),
        (
            "The best score, ties by name",
            "import sqlite3\nconn = sqlite3.connect(':memory:')\nopen('s.csv', 'w', encoding='utf-8').write('name,score\\nzed,88\\namy,88\\nbo,12\\n')\nimport_scores(conn, 's.csv')\nassert best(conn) == ('amy', 88)",
        ),
        (
            "An empty table and a second import",
            "import sqlite3\nconn = sqlite3.connect(':memory:')\nopen('s.csv', 'w', encoding='utf-8').write('name,score\\n')\nassert import_scores(conn, 's.csv') == 0\nassert best(conn) is None\nopen('t.csv', 'w', encoding='utf-8').write('name,score\\nkim,60\\n')\nassert import_scores(conn, 't.csv') == 1, 'importing again adds to the same table'\nassert best(conn) == ('kim', 60)",
        ),
        (
            "Committed",
            "import sqlite3, os\nif os.path.exists('db.sqlite'):\n    os.remove('db.sqlite')\nconn = sqlite3.connect('db.sqlite')\nopen('s.csv', 'w', encoding='utf-8').write('name,score\\nada,90\\n')\nimport_scores(conn, 's.csv')\nother = sqlite3.connect('db.sqlite')\nassert other.execute('SELECT COUNT(*) FROM scores').fetchone() == (1,), 'commit, so another connection sees the rows'\nother.close()\nconn.close()",
        ),
    ],
    [
        'import csv\n\n\ndef import_scores(conn, path):\n    conn.execute("CREATE TABLE IF NOT EXISTS scores (name TEXT, score INTEGER)")\n    good = []\n    with open(path, newline="", encoding="utf-8") as f:\n        for row in csv.DictReader(f):\n            name = (row.get("name") or "").strip()\n            raw = (row.get("score") or "").strip()\n            if not name or not raw.isdigit():\n                continue\n            good.append((name, int(raw)))\n    conn.executemany("INSERT INTO scores VALUES (?, ?)", good)\n    conn.commit()\n    return len(good)\n\n\ndef best(conn):\n    return conn.execute("SELECT name, score FROM scores ORDER BY score DESC, name LIMIT 1").fetchone()\n',
        'import csv\n\n\ndef import_scores(conn, path):\n    conn.execute("CREATE TABLE IF NOT EXISTS scores (name TEXT, score INTEGER)")\n    good = []\n    with open(path, newline="", encoding="utf-8") as f:\n        for row in csv.DictReader(f):\n            name = (row.get("name") or "").strip()\n            raw = (row.get("score") or "").strip()\n            if not name or not raw.isdigit() or int(raw) > 100:\n                continue\n            good.append((name, int(raw)))\n    conn.executemany("INSERT INTO scores VALUES (?, ?)", good)\n    return len(good)\n\n\ndef best(conn):\n    return conn.execute("SELECT name, score FROM scores ORDER BY score DESC, name LIMIT 1").fetchone()\n',
        'import csv\n\n\ndef import_scores(conn, path):\n    conn.execute("CREATE TABLE IF NOT EXISTS scores (name TEXT, score INTEGER)")\n    good = []\n    with open(path, newline="", encoding="utf-8") as f:\n        for row in csv.DictReader(f):\n            name = (row.get("name") or "").strip()\n            raw = (row.get("score") or "").strip()\n            if not name or not raw.isdigit() or int(raw) > 100:\n                continue\n            good.append((name, int(raw)))\n    conn.executemany("INSERT INTO scores VALUES (?, ?)", good)\n    conn.commit()\n    return len(good)\n\n\ndef best(conn):\n    return conn.execute("SELECT name, score FROM scores ORDER BY score DESC LIMIT 1").fetchone()\n',
    ],
    [
        "csv.DictReader(f) gives each row as a dict keyed by the header: row['name'], row['score'].",
        "raw.isdigit() is True only for whole numbers without a sign or a point; then check int(raw) <= 100.",
        "Collect good rows in a list, then conn.executemany('INSERT INTO scores VALUES (?, ?)', good) and conn.commit(). For best: ORDER BY score DESC, name LIMIT 1 and fetchone().",
    ],
    "Real data files always contain some bad rows, so an import validates each row and reports how many it kept rather than stopping at the first problem. executemany with one commit is far faster than committing row by row, and it makes the import all-or-nothing. Without the commit, another connection (or the next run of the program) sees an empty table, which is why the last test opens a second connection. ORDER BY score DESC, name makes the tie-break explicit; without it SQLite may return either row.",
    'import csv\n\n\ndef import_scores(conn, path):\n    """Load the good rows of a name,score CSV file into the scores table; return how many."""\n    pass\n\n\ndef best(conn):\n    """(name, score) of the highest score, or None."""\n    pass\n',
)

# ---------------------------------------------------------------- chapter 14
ex(
    "14.1",
    "Frame messages on a socket",
    "A TCP socket delivers a stream of bytes, not messages: one recv() may return half a message, or two and a bit. Programs therefore frame each message. Write the framing for a simple protocol: each message is sent as its length in 4 bytes (big-endian) followed by the message text in UTF-8.\n\n"
    "Specification:\n"
    '- encode(message) returns the bytes to send, for example encode("hi") is b"\\x00\\x00\\x00\\x02hi".\n'
    "- decode(buffer) takes all the bytes received so far and returns (messages, rest): a list of every complete message, and the bytes of an incomplete message still waiting for the rest.\n\n"
    'Examples:\n- decode(encode("hi") + encode("yo")) returns (["hi", "yo"], b"")\n- decode(encode("hello")[:6]) returns ([], the same 6 bytes)\n\n'
    'Hint: int.to_bytes(4, "big") and int.from_bytes(b, "big") convert between numbers and bytes; lengths count bytes, not characters.',
    'def encode(message):\n    """Length-prefixed bytes for one message."""\n    data = message.encode("utf-8")\n    return len(data).to_bytes(4, "big") + data\n\n\ndef decode(buffer):\n    """(complete messages, leftover bytes) from the bytes received so far."""\n    messages = []\n    while len(buffer) >= 4:\n        size = int.from_bytes(buffer[:4], "big")\n        if len(buffer) < 4 + size:\n            break  # the rest of this message has not arrived yet\n        messages.append(buffer[4 : 4 + size].decode("utf-8"))\n        buffer = buffer[4 + size :]\n    return messages, buffer\n',
    [
        (
            "Encoding",
            'assert encode("hi") == b"\\x00\\x00\\x00\\x02hi"\nassert encode("") == b"\\x00\\x00\\x00\\x00"\nassert encode("é") == b"\\x00\\x00\\x00\\x02\\xc3\\xa9", "the length counts bytes: é is 2 bytes in UTF-8"',
        ),
        (
            "Several messages in one read",
            'assert decode(encode("hi") + encode("yo")) == (["hi", "yo"], b"")\nassert decode(encode("") + encode("x")) == (["", "x"], b"")',
        ),
        (
            "Partial messages wait for the rest",
            'data = encode("hello") + encode("world")\nfirst, rest = decode(data[:12])\nassert first == ["hello"], "the first message is complete"\nassert rest == data[9:12], "the start of the second is kept"\nmore, rest = decode(rest + data[12:])\nassert (more, rest) == (["world"], b"")\nassert decode(b"\\x00\\x00") == ([], b"\\x00\\x00"), "even the length can arrive in pieces"',
        ),
        (
            "Byte by byte",
            'data = encode("one") + encode("två") + encode("three")\ngot, buf = [], b""\nfor i in range(len(data)):\n    buf += data[i : i + 1]\n    msgs, buf = decode(buf)\n    got += msgs\nassert got == ["one", "två", "three"] and buf == b""',
        ),
    ],
    [
        'def encode(message):\n    return len(message).to_bytes(4, "big") + message.encode("utf-8")\n\n\ndef decode(buffer):\n    messages = []\n    while len(buffer) >= 4:\n        size = int.from_bytes(buffer[:4], "big")\n        if len(buffer) < 4 + size:\n            break\n        messages.append(buffer[4 : 4 + size].decode("utf-8"))\n        buffer = buffer[4 + size :]\n    return messages, buffer\n',
        'def encode(message):\n    data = message.encode("utf-8")\n    return len(data).to_bytes(4, "big") + data\n\n\ndef decode(buffer):\n    messages = []\n    while len(buffer) >= 4:\n        size = int.from_bytes(buffer[:4], "big")\n        messages.append(buffer[4 : 4 + size].decode("utf-8", "replace"))\n        buffer = buffer[4 + size :]\n    return messages, buffer\n',
        'def encode(message):\n    data = message.encode("utf-8")\n    return len(data).to_bytes(4, "little") + data\n\n\ndef decode(buffer):\n    messages = []\n    while len(buffer) >= 4:\n        size = int.from_bytes(buffer[:4], "little")\n        if len(buffer) < 4 + size:\n            break\n        messages.append(buffer[4 : 4 + size].decode("utf-8"))\n        buffer = buffer[4 + size :]\n    return messages, buffer\n',
    ],
    [
        'encode: data = message.encode("utf-8"), then len(data).to_bytes(4, "big") + data.',
        "decode: loop while at least 4 bytes are there; read the size from the first 4.",
        "If fewer than 4 + size bytes are there, stop and return what is left; otherwise take the message and slice it off the front.",
    ],
    "Length prefixes are how many real protocols frame messages (PostgreSQL, Kafka, gRPC over HTTP/2, WebSocket frames). The bug this exercise trains against is assuming one recv() returns one message: on a fast local test it usually does, so the program works until it runs over a real network. Counting characters instead of bytes is the second classic: it works for English and breaks on the first é. A socket loop then becomes: buffer += sock.recv(4096); messages, buffer = decode(buffer).",
    'def encode(message):\n    """Length-prefixed bytes for one message."""\n    pass\n\n\ndef decode(buffer):\n    """(complete messages, leftover bytes) from the bytes received so far."""\n    pass\n',
)

ex(
    "14.2",
    "Build URLs and retry politely",
    "Two helpers every program that talks to a web API needs.\n\n"
    "Specification:\n"
    "- api_url(base, path, params) joins base and path with exactly one / between them, and adds params (a dict) as a query string with urllib.parse.urlencode, keys in the order given. An empty dict adds no ?.\n"
    "- retry_delays(attempts, first=1.0, limit=30.0) returns the list of seconds to wait before each retry: first, then doubling each time, but never more than limit. attempts is the number of retries; 0 gives [].\n\n"
    'Examples:\n- api_url("https://api.example.com/", "/v1/search", {"q": "tea pot", "page": 2}) returns "https://api.example.com/v1/search?q=tea+pot&page=2"\n- retry_delays(5, 1, 10) returns [1, 2, 4, 8, 10]',
    'from urllib.parse import urlencode\n\n\ndef api_url(base, path, params):\n    """base + / + path, with params as a query string."""\n    url = base.rstrip("/") + "/" + path.lstrip("/")\n    if params:\n        url += "?" + urlencode(params)\n    return url\n\n\ndef retry_delays(attempts, first=1.0, limit=30.0):\n    """Seconds to wait before each retry: doubling, capped at limit."""\n    return [min(first * 2**i, limit) for i in range(attempts)]\n',
    [
        (
            "Joining with one slash",
            'for b, p in [("https://a.io/", "/x"), ("https://a.io", "x"), ("https://a.io/", "x"), ("https://a.io", "/x")]:\n    assert api_url(b, p, {}) == "https://a.io/x", (b, p)',
        ),
        (
            "Query strings",
            'assert api_url("https://api.example.com/", "/v1/search", {"q": "tea pot", "page": 2}) == "https://api.example.com/v1/search?q=tea+pot&page=2"\nassert api_url("https://a.io", "s", {"name": "R&D", "x": "é"}) == "https://a.io/s?name=R%26D&x=%C3%A9", "special characters are escaped"',
        ),
        (
            "Doubling delays with a cap",
            "assert retry_delays(5, 1, 10) == [1, 2, 4, 8, 10]\nassert retry_delays(3) == [1.0, 2.0, 4.0]\nassert retry_delays(4, 0.5, 100) == [0.5, 1.0, 2.0, 4.0]",
        ),
        ("No retries", "assert retry_delays(0) == []\nassert retry_delays(8, 5, 5) == [5] * 8"),
    ],
    [
        'from urllib.parse import urlencode\n\n\ndef api_url(base, path, params):\n    url = base + "/" + path\n    if params:\n        url += "?" + urlencode(params)\n    return url\n\n\ndef retry_delays(attempts, first=1.0, limit=30.0):\n    return [min(first * 2**i, limit) for i in range(attempts)]\n',
        'def api_url(base, path, params):\n    url = base.rstrip("/") + "/" + path.lstrip("/")\n    if params:\n        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())\n    return url\n\n\ndef retry_delays(attempts, first=1.0, limit=30.0):\n    return [min(first * 2**i, limit) for i in range(attempts)]\n',
        'from urllib.parse import urlencode\n\n\ndef api_url(base, path, params):\n    url = base.rstrip("/") + "/" + path.lstrip("/")\n    if params:\n        url += "?" + urlencode(params)\n    return url\n\n\ndef retry_delays(attempts, first=1.0, limit=30.0):\n    return [first * 2**i for i in range(attempts)]\n',
    ],
    [
        'Strip the slashes where the parts meet: base.rstrip("/") + "/" + path.lstrip("/").',
        "urlencode(params) escapes spaces, & and non-ASCII characters for you; add it after a ? only if params is not empty.",
        "retry_delays: first * 2 ** i for each retry i, passed through min(..., limit).",
    ],
    "Gluing strings for URLs breaks on the first value containing a space, & or an accented letter; urlencode escapes them so the server reads what you meant. Exponential back-off with a cap is the polite way to retry: a struggling server gets more breathing room each time instead of a flood of instant retries. Production clients also add random jitter so thousands of clients do not retry at the same moment.",
    'from urllib.parse import urlencode\n\n\ndef api_url(base, path, params):\n    """base + / + path, with params as a query string."""\n    pass\n\n\ndef retry_delays(attempts, first=1.0, limit=30.0):\n    """Seconds to wait before each retry: doubling, capped at limit."""\n    pass\n',
)

ex(
    "14.3",
    "A chat room's rules",
    "A chat server that handles many clients does two jobs: moving bytes between sockets (socketserver or asyncio) and deciding who receives what. Write the second part as a class, so it can be tested without a network.\n\n"
    "Specification: class ChatRoom.\n"
    '- join(name) adds a member and returns a dict mapping each member\'s name to the list of lines they should receive. The other members get "* NAME joined"; the newcomer gets "Welcome, NAME. Here: A, B" listing the other members alphabetically, or "Welcome, NAME. Here: nobody else". A name already in the room raises ValueError.\n'
    '- say(name, text) returns the same kind of dict: every other member gets "NAME: TEXT". A text starting with /who sends only the sender a line "Here: " plus all members alphabetically. An unknown name raises KeyError.\n'
    '- leave(name) removes the member and tells the others "* NAME left".\n'
    "- Members who should receive nothing are left out of the dict.\n\n"
    'Example: after join("ann"), join("bo") returns {"ann": ["* bo joined"], "bo": ["Welcome, bo. Here: ann"]}.',
    'class ChatRoom:\n    """Who receives which line; the server only moves the bytes."""\n\n    def __init__(self):\n        self.members = set()\n\n    def _to_others(self, sender, line):\n        return {m: [line] for m in self.members if m != sender}\n\n    def join(self, name):\n        if name in self.members:\n            raise ValueError(f"{name} is already here")\n        others = sorted(self.members)\n        self.members.add(name)\n        out = self._to_others(name, f"* {name} joined")\n        out[name] = [f"Welcome, {name}. Here: {\', \'.join(others) or \'nobody else\'}"]\n        return out\n\n    def say(self, name, text):\n        if name not in self.members:\n            raise KeyError(name)\n        if text.startswith("/who"):\n            return {name: ["Here: " + ", ".join(sorted(self.members))]}\n        return self._to_others(name, f"{name}: {text}")\n\n    def leave(self, name):\n        self.members.remove(name)\n        return self._to_others(name, f"* {name} left")\n',
    [
        (
            "Joining",
            'room = ChatRoom()\nassert room.join("ann") == {"ann": ["Welcome, ann. Here: nobody else"]}\nassert room.join("bo") == {"ann": ["* bo joined"], "bo": ["Welcome, bo. Here: ann"]}\nassert room.join("al")["al"] == ["Welcome, al. Here: ann, bo"], "the others, alphabetically"',
        ),
        (
            "Duplicate names",
            'room = ChatRoom()\nroom.join("ann")\n'
            + raises('room.join("ann")', "ValueError", "a name already in the room raises ValueError"),
        ),
        (
            "Messages go to everyone else",
            'room = ChatRoom()\nfor n in ("ann", "bo", "cy"):\n    room.join(n)\nassert room.say("bo", "hi all") == {"ann": ["bo: hi all"], "cy": ["bo: hi all"]}\nsolo = ChatRoom()\nsolo.join("zed")\nassert solo.say("zed", "anyone?") == {}, "nobody else to tell"',
        ),
        (
            "/who and unknown senders",
            'room = ChatRoom()\nfor n in ("cy", "ann"):\n    room.join(n)\nassert room.say("cy", "/who") == {"cy": ["Here: ann, cy"]}\n'
            + raises('room.say("ghost", "boo")', "KeyError", "an unknown sender raises KeyError"),
        ),
        (
            "Leaving",
            'room = ChatRoom()\nfor n in ("ann", "bo"):\n    room.join(n)\nassert room.leave("ann") == {"bo": ["* ann left"]}\nassert room.say("bo", "/who") == {"bo": ["Here: bo"]}\nassert room.join("ann")["ann"] == ["Welcome, ann. Here: bo"], "the name is free again"',
        ),
    ],
    [
        'class ChatRoom:\n    def __init__(self):\n        self.members = set()\n\n    def _to_others(self, sender, line):\n        return {m: [line] for m in self.members}\n\n    def join(self, name):\n        if name in self.members:\n            raise ValueError(name)\n        others = sorted(self.members)\n        self.members.add(name)\n        out = self._to_others(name, f"* {name} joined")\n        out[name] = [f"Welcome, {name}. Here: {\', \'.join(others) or \'nobody else\'}"]\n        return out\n\n    def say(self, name, text):\n        if name not in self.members:\n            raise KeyError(name)\n        if text.startswith("/who"):\n            return {name: ["Here: " + ", ".join(sorted(self.members))]}\n        return self._to_others(name, f"{name}: {text}")\n\n    def leave(self, name):\n        self.members.remove(name)\n        return self._to_others(name, f"* {name} left")\n',
        'class ChatRoom:\n    def __init__(self):\n        self.members = set()\n\n    def _to_others(self, sender, line):\n        return {m: [line] for m in self.members if m != sender}\n\n    def join(self, name):\n        others = sorted(self.members)\n        self.members.add(name)\n        out = self._to_others(name, f"* {name} joined")\n        out[name] = [f"Welcome, {name}. Here: {\', \'.join(others) or \'nobody else\'}"]\n        return out\n\n    def say(self, name, text):\n        if name not in self.members:\n            raise KeyError(name)\n        if text.startswith("/who"):\n            return {name: ["Here: " + ", ".join(sorted(self.members))]}\n        return self._to_others(name, f"{name}: {text}")\n\n    def leave(self, name):\n        self.members.remove(name)\n        return self._to_others(name, f"* {name} left")\n',
        'class ChatRoom:\n    def __init__(self):\n        self.members = set()\n\n    def _to_others(self, sender, line):\n        return {m: [line] for m in self.members if m != sender}\n\n    def join(self, name):\n        if name in self.members:\n            raise ValueError(name)\n        others = sorted(self.members)\n        self.members.add(name)\n        out = self._to_others(name, f"* {name} joined")\n        out[name] = [f"Welcome, {name}. Here: {\', \'.join(others) or \'nobody else\'}"]\n        return out\n\n    def say(self, name, text):\n        if name not in self.members:\n            raise KeyError(name)\n        if text.startswith("/who"):\n            return {name: ["Here: " + ", ".join(sorted(self.members))]}\n        return self._to_others(name, f"{name}: {text}")\n\n    def leave(self, name):\n        out = self._to_others(name, f"* {name} left")\n        return out\n',
    ],
    [
        "Keep the members in a set. A helper that builds {member: [line]} for everyone except the sender saves repeating yourself.",
        "In join, take sorted(self.members) before adding the newcomer, so the welcome lists only the others.",
        "', '.join(names) or 'nobody else' gives the fallback when the list is empty.",
    ],
    "Splitting a server into an I/O layer and a pure rules layer is how networked programs stay testable: the socketserver or asyncio handler reads a line, calls room.say(name, line), and writes each returned line to the matching connection. The same ChatRoom works unchanged whether the I/O layer uses threads (socketserver.ThreadingTCPServer, where you would protect it with a Lock) or asyncio, and its tests run in milliseconds with no ports involved.",
    'class ChatRoom:\n    """Who receives which line; the server only moves the bytes."""\n\n    def __init__(self):\n        self.members = set()\n\n    def join(self, name):\n        pass\n\n    def say(self, name, text):\n        pass\n\n    def leave(self, name):\n        pass\n',
)

# ---------------------------------------------------------------- chapter 15
ex(
    "15.1",
    "Collect the links on a page",
    "Write a small scraper with html.parser: given the HTML of a page, collect where its links point.\n\n"
    "Specification: links(html) returns the href values of all <a> tags, in the order they appear, each only once.\n"
    "- Skip <a> tags with no href, an empty href, or an href that starts with # (a link within the page).\n"
    "- Strip spaces around each href.\n"
    "- Use a subclass of html.parser.HTMLParser, not regular expressions.\n\n"
    'Example: links(\'<a href="/a">A</a> <a href="#top">top</a> <a href=" /b ">B</a> <a href="/a">again</a>\') returns ["/a", "/b"].',
    'from html.parser import HTMLParser\n\n\nclass _LinkParser(HTMLParser):\n    def __init__(self):\n        super().__init__()\n        self.found = []\n\n    def handle_starttag(self, tag, attrs):\n        if tag != "a":\n            return\n        href = (dict(attrs).get("href") or "").strip()\n        if href and not href.startswith("#") and href not in self.found:\n            self.found.append(href)\n\n\ndef links(html):\n    """The distinct link targets in html, in order."""\n    parser = _LinkParser()\n    parser.feed(html)\n    parser.close()\n    return parser.found\n',
    [
        (
            "Basic links",
            'assert links(\'<a href="/a">A</a> <a href="#top">top</a> <a href=" /b ">B</a> <a href="/a">again</a>\') == ["/a", "/b"]',
        ),
        (
            "Tags and attributes written differently",
            'html = \'<A HREF="/x">x</A><a class="nav" href=/y>y</a><a title="no link">z</a><a href="">e</a><link href="/style.css">\'\nassert links(html) == ["/x", "/y"], "tag names in any case, unquoted values; <link> is not a link"',
        ),
        (
            "Entities are decoded",
            'assert links(\'<a href="/search?a=1&amp;b=2">s</a>\') == ["/search?a=1&b=2"]',
        ),
        ("No links", 'assert links("<p>Nothing <b>here</b></p>") == []\nassert links("") == []'),
        (
            "Uses HTMLParser",
            'assert "HTMLParser" in code, "subclass html.parser.HTMLParser"\nassert "re.findall" not in code and "re.search" not in code, "parse the HTML instead of matching it with regular expressions"',
        ),
    ],
    [
        'import re\n\n\ndef links(html):\n    out = []\n    for href in re.findall(r\'href="([^"]*)"\', html):\n        href = href.strip()\n        if href and not href.startswith("#") and href not in out:\n            out.append(href)\n    return out\n\n\n# HTMLParser not used\n',
        'from html.parser import HTMLParser\n\n\nclass _LinkParser(HTMLParser):\n    def __init__(self):\n        super().__init__()\n        self.found = []\n\n    def handle_starttag(self, tag, attrs):\n        href = (dict(attrs).get("href") or "").strip()\n        if href and not href.startswith("#") and href not in self.found:\n            self.found.append(href)\n\n\ndef links(html):\n    parser = _LinkParser()\n    parser.feed(html)\n    return parser.found\n',
        'from html.parser import HTMLParser\n\n\nclass _LinkParser(HTMLParser):\n    def __init__(self):\n        super().__init__()\n        self.found = []\n\n    def handle_starttag(self, tag, attrs):\n        if tag != "a":\n            return\n        href = (dict(attrs).get("href") or "").strip()\n        if href and not href.startswith("#"):\n            self.found.append(href)\n\n\ndef links(html):\n    parser = _LinkParser()\n    parser.feed(html)\n    return parser.found\n',
    ],
    [
        "Subclass HTMLParser, call super().__init__() in your __init__, and keep a list of what you found.",
        "handle_starttag(self, tag, attrs) is called for every opening tag; tag is lower-cased for you and attrs is a list of (name, value) pairs, so dict(attrs).get('href') reads the link.",
        "In links(), make a parser, feed(html), and return its list.",
    ],
    "HTMLParser deals with what real pages contain and regular expressions miss: upper-case tags, unquoted or single-quoted attributes, attributes in any order, and entities such as &amp; (decoded for you). It also hands you the tag name, so a <link> stylesheet is not mistaken for a link. For bigger jobs Beautiful Soup or lxml give you a searchable tree, but they rest on the same idea: parse first, then ask questions.",
    'from html.parser import HTMLParser\n\n\ndef links(html):\n    """The distinct link targets in html, in order."""\n    pass\n',
)

ex(
    "15.2",
    "Match a route like Flask does",
    "A web framework decides which function handles a request by matching its path against routes such as /users/<name>. Write that matcher.\n\n"
    "Specification: match(route, path) returns a dict of the values captured by the <...> parts, or None if the path does not match.\n"
    "- Both are split on /. They match when they have the same number of parts and every fixed part is equal.\n"
    "- A part <name> captures any non-empty text. A part <int:name> captures only digits, stored as an int.\n"
    "- A trailing / is ignored on both, so /about and /about/ match.\n\n"
    'Examples:\n- match("/users/<name>", "/users/ada") returns {"name": "ada"}\n- match("/posts/<int:id>", "/posts/42") returns {"id": 42}\n- match("/posts/<int:id>", "/posts/latest") returns None',
    'def match(route, path):\n    """Captured values if path fits route, else None."""\n    want = route.rstrip("/").split("/")\n    got = path.rstrip("/").split("/")\n    if len(want) != len(got):\n        return None\n    found = {}\n    for pattern, part in zip(want, got):\n        if pattern.startswith("<") and pattern.endswith(">"):\n            kind, _, name = pattern[1:-1].rpartition(":")\n            if not part or (kind == "int" and not part.isdigit()):\n                return None\n            found[name] = int(part) if kind == "int" else part\n        elif pattern != part:\n            return None\n    return found\n',
    [
        (
            "Fixed routes",
            'assert match("/about", "/about") == {}\nassert match("/about", "/about/") == {}\nassert match("/", "/") == {}\nassert match("/about", "/contact") is None',
        ),
        (
            "Captures",
            'assert match("/users/<name>", "/users/ada") == {"name": "ada"}\nassert match("/users/<name>/posts/<slug>", "/users/bo/posts/hello-world") == {"name": "bo", "slug": "hello-world"}',
        ),
        (
            "Whole numbers",
            'assert match("/posts/<int:id>", "/posts/42") == {"id": 42}\nassert match("/posts/<int:id>", "/posts/latest") is None\nassert match("/posts/<int:id>", "/posts/-1") is None',
        ),
        (
            "Lengths must agree",
            'assert match("/users/<name>", "/users/ada/") == {"name": "ada"}\nassert match("/users/<name>", "/users") is None\nassert match("/users/<name>", "/users/ada/extra") is None\nassert match("/users/<name>", "/users//") is None, "an empty part is not captured"',
        ),
    ],
    [
        'def match(route, path):\n    want = route.split("/")\n    got = path.split("/")\n    if len(want) != len(got):\n        return None\n    found = {}\n    for pattern, part in zip(want, got):\n        if pattern.startswith("<") and pattern.endswith(">"):\n            kind, _, name = pattern[1:-1].rpartition(":")\n            if not part or (kind == "int" and not part.isdigit()):\n                return None\n            found[name] = int(part) if kind == "int" else part\n        elif pattern != part:\n            return None\n    return found\n',
        'def match(route, path):\n    want = route.rstrip("/").split("/")\n    got = path.rstrip("/").split("/")\n    found = {}\n    for pattern, part in zip(want, got):\n        if pattern.startswith("<") and pattern.endswith(">"):\n            kind, _, name = pattern[1:-1].rpartition(":")\n            if not part or (kind == "int" and not part.isdigit()):\n                return None\n            found[name] = int(part) if kind == "int" else part\n        elif pattern != part:\n            return None\n    return found\n',
        'def match(route, path):\n    want = route.rstrip("/").split("/")\n    got = path.rstrip("/").split("/")\n    if len(want) != len(got):\n        return None\n    found = {}\n    for pattern, part in zip(want, got):\n        if pattern.startswith("<") and pattern.endswith(">"):\n            kind, _, name = pattern[1:-1].rpartition(":")\n            found[name] = int(part) if kind == "int" else part\n        elif pattern != part:\n            return None\n    return found\n',
    ],
    [
        'Remove a trailing / with rstrip("/") and split both strings on "/"; different lengths mean no match.',
        'Walk the two lists together with zip. A part like <int:id> can be split with pattern[1:-1].rpartition(":"), which gives ("int", ":", "id"), or ("", "", "name") for <name>.',
        "part.isdigit() checks an int capture; return None as soon as anything does not fit.",
    ],
    'This is a simplified version of what Flask (through Werkzeug) does for @app.route("/posts/<int:id>"): the captured values become the view function\'s arguments, already converted, and a path that does not convert gives a 404 instead of a crash inside your view. zip stops at the shorter list, which is why the length check must come first; without it /users would match /users/<name>.',
    'def match(route, path):\n    """Captured values if path fits route, else None."""\n    pass\n',
)

ex(
    "15.3",
    "Read a JSON API reply carefully",
    "Data from a web service can be missing fields or have the wrong types. Write the function that turns a weather API reply into the few values your program needs, and refuses bad data clearly.\n\n"
    'Specification: summarise(text) takes the reply body (a JSON string) shaped like {"city": "Oslo", "days": [{"min": -3, "max": 2}, ...]} and returns a dict {"city": ..., "low": ..., "high": ...} with the lowest min and the highest max over all days.\n'
    "- Raise ValueError with a message if the text is not valid JSON, if city is missing or not a string, if days is missing or empty, or if any day lacks a numeric min or max.\n"
    "- Numbers may be int or float (but True and False are not numbers here).\n\n"
    'Example: summarise(\'{"city": "Oslo", "days": [{"min": -3, "max": 2}, {"min": -5, "max": 4}]}\') returns {"city": "Oslo", "low": -5, "high": 4}.',
    'import json\n\n\ndef _number(day, key):\n    value = day.get(key) if isinstance(day, dict) else None\n    if isinstance(value, bool) or not isinstance(value, (int, float)):\n        raise ValueError(f"each day needs a numeric {key}")\n    return value\n\n\ndef summarise(text):\n    """City, lowest min and highest max from a weather reply."""\n    try:\n        data = json.loads(text)\n    except json.JSONDecodeError as e:\n        raise ValueError(f"not JSON: {e}") from None\n    if not isinstance(data, dict) or not isinstance(data.get("city"), str):\n        raise ValueError("city is missing")\n    days = data.get("days")\n    if not isinstance(days, list) or not days:\n        raise ValueError("days is missing or empty")\n    return {\n        "city": data["city"],\n        "low": min(_number(d, "min") for d in days),\n        "high": max(_number(d, "max") for d in days),\n    }\n',
    [
        (
            "A good reply",
            'r = summarise(\'{"city": "Oslo", "days": [{"min": -3, "max": 2}, {"min": -5, "max": 4}]}\')\nassert r == {"city": "Oslo", "low": -5, "high": 4}\nassert summarise(\'{"city": "Rome", "days": [{"min": 11.5, "max": 19.25}]}\') == {"city": "Rome", "low": 11.5, "high": 19.25}',
        ),
        (
            "Not JSON",
            raises(
                'summarise("<html>Server error</html>")',
                "ValueError",
                "text that is not JSON raises ValueError",
            ),
        ),
        (
            "Missing or wrong fields",
            "\n".join(
                raises(f"summarise({t!r})", "ValueError", f"{t} should raise ValueError")
                for t in [
                    '{"days": [{"min": 1, "max": 2}]}',
                    '{"city": 7, "days": [{"min": 1, "max": 2}]}',
                    '{"city": "X"}',
                    '{"city": "X", "days": []}',
                    "[1, 2]",
                ]
            ),
        ),
        (
            "Bad days",
            "\n".join(
                raises(f"summarise({t!r})", "ValueError", f"{t} should raise ValueError")
                for t in [
                    '{"city": "X", "days": [{"min": 1}]}',
                    '{"city": "X", "days": [{"min": "1", "max": 2}]}',
                    '{"city": "X", "days": [{"min": true, "max": 2}]}',
                    '{"city": "X", "days": [3]}',
                ]
            ),
        ),
    ],
    [
        'import json\n\n\ndef summarise(text):\n    data = json.loads(text)\n    days = data["days"]\n    return {"city": data["city"], "low": min(d["min"] for d in days), "high": max(d["max"] for d in days)}\n',
        'import json\n\n\ndef _number(day, key):\n    value = day.get(key) if isinstance(day, dict) else None\n    if not isinstance(value, (int, float)):\n        raise ValueError(key)\n    return value\n\n\ndef summarise(text):\n    try:\n        data = json.loads(text)\n    except json.JSONDecodeError as e:\n        raise ValueError(str(e)) from None\n    if not isinstance(data, dict) or not isinstance(data.get("city"), str):\n        raise ValueError("city is missing")\n    days = data.get("days")\n    if not isinstance(days, list) or not days:\n        raise ValueError("days is missing or empty")\n    return {"city": data["city"], "low": min(_number(d, "min") for d in days), "high": max(_number(d, "max") for d in days)}\n',
        'import json\n\n\ndef _number(day, key):\n    value = day.get(key) if isinstance(day, dict) else None\n    if isinstance(value, bool) or not isinstance(value, (int, float)):\n        raise ValueError(key)\n    return value\n\n\ndef summarise(text):\n    try:\n        data = json.loads(text)\n    except json.JSONDecodeError as e:\n        raise ValueError(str(e)) from None\n    if not isinstance(data, dict) or not isinstance(data.get("city"), str):\n        raise ValueError("city is missing")\n    days = data.get("days") or [{"min": 0, "max": 0}]\n    return {"city": data["city"], "low": min(_number(d, "min") for d in days), "high": max(_number(d, "max") for d in days)}\n',
    ],
    [
        "Catch json.JSONDecodeError around json.loads and raise ValueError instead.",
        "Check each field with isinstance before using it: isinstance(data, dict), isinstance(city, str), a non-empty list for days.",
        "In Python, True is an int (isinstance(True, int) is True), so reject bool before accepting int or float.",
    ],
    "An API reply is input from outside your program, so it gets the same suspicion as anything a user types: a server under load returns an HTML error page, a new API version renames a field. Turning every such problem into one exception type with a clear message means the caller needs a single except ValueError, and the error says what was wrong rather than surfacing as a KeyError three functions later. The bool check is a real Python quirk: JSON true becomes True, which is an int.",
    'import json\n\n\ndef summarise(text):\n    """City, lowest min and highest max from a weather reply."""\n    pass\n',
)

# ---------------------------------------------------------------- chapter 16
ex(
    "16.1",
    "Examples that test themselves",
    "Write slugify(title), which turns a title into the lower-case, hyphenated form used in web addresses, and document it with doctest examples that run.\n\n"
    "Specification:\n"
    "- Lower-case the title, turn every run of characters that are not letters or digits into a single hyphen, and remove hyphens at the start and end.\n"
    "- Letters and digits means str.isalnum() is True, so accented letters stay.\n"
    "- The docstring must contain at least three >>> examples, including one with an empty or punctuation-only title, and all of them must pass when run with doctest.\n\n"
    'Examples:\n- slugify("Hello, World!") returns "hello-world"\n- slugify("  Python 3.14 is out  ") returns "python-3-14-is-out"\n- slugify("Café crème") returns "café-crème"\n- slugify("!!!") returns ""',
    'def slugify(title):\n    """Turn a title into a lower-case, hyphenated slug.\n\n    >>> slugify("Hello, World!")\n    \'hello-world\'\n    >>> slugify("  Python 3.14 is out  ")\n    \'python-3-14-is-out\'\n    >>> slugify("!!!")\n    \'\'\n    """\n    words, current = [], ""\n    for ch in title.lower():\n        if ch.isalnum():\n            current += ch\n        elif current:\n            words.append(current)\n            current = ""\n    if current:\n        words.append(current)\n    return "-".join(words)\n',
    [
        (
            "Slugs",
            'assert slugify("Hello, World!") == "hello-world"\nassert slugify("  Python 3.14 is out  ") == "python-3-14-is-out"\nassert slugify("Café crème") == "café-crème"\nassert slugify("a--b__c") == "a-b-c"',
        ),
        ("Nothing left", 'assert slugify("!!!") == ""\nassert slugify("") == ""'),
        (
            "At least three examples in the docstring",
            'import doctest\nexamples = doctest.DocTestFinder().find(slugify)[0].examples\nassert len(examples) >= 3, f"write at least three >>> examples in the docstring (found {len(examples)})"\nassert any(e.want.strip() in ("\'\'", \'""\') for e in examples), "include an example whose result is the empty string"',
        ),
        (
            "The examples pass",
            'import doctest, io\ntest = doctest.DocTestFinder().find(slugify, globs={"slugify": slugify})[0]\nreport = io.StringIO()\nrunner = doctest.DocTestRunner(verbose=False)\nrunner.run(test, out=report.write)\nassert runner.tries >= 3, "write at least three >>> examples"\nassert runner.failures == 0, "a docstring example fails:\\n" + report.getvalue()[-600:]',
        ),
    ],
    [
        'def slugify(title):\n    """Turn a title into a slug.\n\n    >>> slugify("Hello, World!")\n    \'hello-world\'\n    >>> slugify("A b")\n    \'a-b\'\n    >>> slugify("!!!")\n    \'\'\n    """\n    return "-".join(title.lower().split())\n',
        'def slugify(title):\n    """Turn a title into a slug.\n\n    >>> slugify("Hello, World!")\n    \'hello-world\'\n    """\n    words, current = [], ""\n    for ch in title.lower():\n        if ch.isalnum():\n            current += ch\n        elif current:\n            words.append(current)\n            current = ""\n    if current:\n        words.append(current)\n    return "-".join(words)\n',
        'def slugify(title):\n    """Turn a title into a slug.\n\n    >>> slugify("Hello, World!")\n    \'hello-world\'\n    >>> slugify("Tea time")\n    \'tea time\'\n    >>> slugify("!!!")\n    \'\'\n    """\n    words, current = [], ""\n    for ch in title.lower():\n        if ch.isalnum():\n            current += ch\n        elif current:\n            words.append(current)\n            current = ""\n    if current:\n        words.append(current)\n    return "-".join(words)\n',
    ],
    [
        "Build the words yourself: walk the lower-cased title, add letters and digits to the current word, and when you meet anything else, finish the current word if there is one.",
        'Join the words with "-". Empty words never get added, so there are no double or edge hyphens.',
        "A doctest example is a line starting with >>> followed by the exact repr of the result on the next line, for example 'hello-world' with quotes.",
    ],
    "Doctests make the documentation honest: the examples a reader sees are run, so they cannot silently go out of date. They suit small pure functions like this one; larger behaviour belongs in unittest or pytest. Writing the examples first, as the lesson suggests, is test-driven development in its lightest form. The third wrong answer shows the other edge: a doctest that documents the wrong output fails, which is exactly what you want.",
    'def slugify(title):\n    """Turn a title into a lower-case, hyphenated slug.\n\n    Write at least three examples here, each as a >>> line and the expected result.\n    """\n    pass\n',
)

SHIP_IMPL = (
    "def shipping_cost(weight_kg, express=False):\n"
    '    """Cost in cents: 500 up to 1 kg, plus 200 per started kg above that; express doubles it."""\n'
    "    if weight_kg <= 0:\n"
    '        raise ValueError("weight must be positive")\n'
    "    extra = 0 if weight_kg <= 1 else -(-(weight_kg - 1) // 1)\n"
    "    cost = 500 + 200 * int(extra)\n"
    "    return cost * 2 if express else cost\n"
)

MUTANTS_16 = [
    SHIP_IMPL.replace(
        "0 if weight_kg <= 1 else -(-(weight_kg - 1) // 1)",
        "0 if weight_kg <= 2 else -(-(weight_kg - 2) // 1)",
    ),
    SHIP_IMPL.replace("-(-(weight_kg - 1) // 1)", "(weight_kg - 1) // 1"),
    SHIP_IMPL.replace("return cost * 2 if express else cost", "return cost + 500 if express else cost"),
    SHIP_IMPL.replace('    if weight_kg <= 0:\n        raise ValueError("weight must be positive")\n', ""),
]

RUN_TESTS_16 = (
    "import unittest, io\n"
    "def _run(impl_source):\n"
    "    if impl_source is not None:\n"
    "        scope = {}\n"
    "        exec(impl_source, scope)\n"
    "        ns['shipping_cost'] = scope['shipping_cost']\n"
    "    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ns['TestShippingCost'])\n"
    "    result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)\n"
    "    return result.testsRun, len(result.failures) + len(result.errors)\n"
    "assert 'TestShippingCost' in ns, 'define class TestShippingCost(unittest.TestCase)'\n"
)

ex(
    "16.2",
    "Write the unit tests",
    "This time the function is written for you and the tests are your job. shipping_cost(weight_kg, express=False) is already in the starter code; do not change it. Below it, write class TestShippingCost(unittest.TestCase).\n\n"
    "The function's rules:\n"
    "- Up to and including 1 kg costs 500 cents.\n"
    "- Every started kilogram above 1 kg adds 200 cents (1.2 kg costs 700, 2 kg costs 700, 2.01 kg costs 900).\n"
    "- express=True doubles the price.\n"
    "- A weight of 0 or less raises ValueError.\n\n"
    "Your tests pass if they all pass on the real function, and if they catch four buggy versions of it, one per rule (the grader swaps them in). Write at least four test methods; use assertEqual and assertRaises.",
    SHIP_IMPL
    + "\n\nimport unittest\n\n\nclass TestShippingCost(unittest.TestCase):\n    def test_up_to_one_kg(self):\n        self.assertEqual(shipping_cost(0.5), 500)\n        self.assertEqual(shipping_cost(1), 500)\n\n    def test_each_started_kg(self):\n        self.assertEqual(shipping_cost(1.2), 700)\n        self.assertEqual(shipping_cost(2), 700)\n        self.assertEqual(shipping_cost(2.01), 900)\n\n    def test_express_doubles(self):\n        self.assertEqual(shipping_cost(1, express=True), 1000)\n        self.assertEqual(shipping_cost(3, express=True), 1800)\n\n    def test_bad_weight(self):\n        with self.assertRaises(ValueError):\n            shipping_cost(0)\n        with self.assertRaises(ValueError):\n            shipping_cost(-2)\n",
    [
        (
            "Your tests pass on the real function",
            RUN_TESTS_16
            + "ran, bad = _run(None)\nassert ran >= 4, f'write at least four test methods (found {ran})'\nassert bad == 0, f'{bad} of your tests fail on the correct function, so they expect the wrong thing'",
        ),
    ]
    + [
        (
            f"They catch bug {i + 1}: {what}",
            RUN_TESTS_16
            + f"_ran, bad = _run({m!r})\nassert bad > 0, {('All your tests still pass when ' + what + '. Add a test for that rule.')!r}",
        )
        for i, (m, what) in enumerate(
            zip(
                MUTANTS_16,
                [
                    "the second kilogram is free",
                    "part of a kilogram above 1 kg is not charged",
                    "express adds 500 instead of doubling",
                    "a weight of 0 or less is accepted",
                ],
            )
        )
    ],
    [
        SHIP_IMPL
        + "\n\nimport unittest\n\n\nclass TestShippingCost(unittest.TestCase):\n    def test_light(self):\n        self.assertEqual(shipping_cost(0.5), 500)\n\n    def test_two(self):\n        self.assertEqual(shipping_cost(2), 700)\n\n    def test_three(self):\n        self.assertEqual(shipping_cost(3), 900)\n\n    def test_express(self):\n        self.assertEqual(shipping_cost(1, express=True), 1000)\n",
        SHIP_IMPL
        + "\n\nimport unittest\n\n\nclass TestShippingCost(unittest.TestCase):\n    def test_up_to_one_kg(self):\n        self.assertEqual(shipping_cost(1), 500)\n\n    def test_each_started_kg(self):\n        self.assertEqual(shipping_cost(1.2), 600)\n\n    def test_express_doubles(self):\n        self.assertEqual(shipping_cost(1, express=True), 1000)\n\n    def test_bad_weight(self):\n        with self.assertRaises(ValueError):\n            shipping_cost(0)\n",
    ],
    [
        "Each rule needs at least one test, and the edges matter most: exactly 1 kg, just above 1 kg (such as 1.2), a whole number of kilograms (2), and just above it (2.01).",
        "For express, check a weight where doubling and adding a fixed amount give different answers, for example 3 kg: 900 doubled is 1800.",
        "with self.assertRaises(ValueError): shipping_cost(0) checks the error.",
    ],
    "This is how the grader of this course judges tests, and how mutation testing tools such as mutmut judge them: good tests fail when the code is wrong. A test suite can pass and still be weak; the first wrong answer has four passing tests and misses three of the four bugs because it never checks exactly 1 kg, a fractional kilogram or a bad weight. Boundary values (exactly at a limit, just above it) catch most real bugs, because that is where < and <= differ.",
    SHIP_IMPL
    + "\n\nimport unittest\n\n\nclass TestShippingCost(unittest.TestCase):\n    # Write at least four test methods here, each starting with test_.\n    pass\n",
)

COUNTING = (
    "class CountingList(list):\n"
    "    lookups = 0\n"
    "    def __contains__(self, item):\n"
    "        CountingList.lookups += len(self)  # what a search through a list costs\n"
    "        return list.__contains__(self, item)\n"
    "    def index(self, *a):\n"
    "        CountingList.lookups += len(self)\n"
    "        return list.index(self, *a)\n"
    "    def count(self, *a):\n"
    "        CountingList.lookups += len(self)\n"
    "        return list.count(self, *a)\n"
)

ex(
    "16.3",
    "Find and fix the slow spot",
    "A profiler showed that this function takes most of a report's time:\n\n"
    "    def shared_users(today, yesterday):\n"
    "        return sorted(u for u in today if u in yesterday)\n\n"
    "With 100,000 users on each day it searches the whole yesterday list for every user in today: about 10 billion comparisons.\n\n"
    "Specification: rewrite shared_users(today, yesterday) so it returns the same result, the sorted list of users in both lists (each user once), but never searches through a list. The grader passes lists that count how much searching your code does.\n\n"
    'Example: shared_users(["cy", "ann", "bo"], ["bo", "dee", "cy"]) returns ["bo", "cy"].\n\n'
    "Edge cases: duplicates appear once; either list may be empty.",
    'def shared_users(today, yesterday):\n    """Sorted users present in both lists, each once."""\n    return sorted(set(today) & set(yesterday))\n',
    [
        (
            "Same answers as before",
            'assert shared_users(["cy", "ann", "bo"], ["bo", "dee", "cy"]) == ["bo", "cy"]\nassert shared_users(["a", "a", "b"], ["a", "a"]) == ["a"], "each user once"\nassert shared_users([], ["x"]) == [] and shared_users(["x"], []) == []',
        ),
        (
            "No searching through lists",
            COUNTING
            + 'today = CountingList(f"user{i}" for i in range(2000))\nyesterday = CountingList(f"user{i}" for i in range(1000, 3000))\nresult = shared_users(today, yesterday)\nassert result == sorted(f"user{i}" for i in range(1000, 2000))\nassert CountingList.lookups < 10_000, f"your code searched lists {CountingList.lookups:,} item-steps deep; turn them into sets first"',
        ),
        (
            "Fast on big inputs",
            'import time\ntoday = [f"u{i}" for i in range(100_000)]\nyesterday = [f"u{i}" for i in range(50_000, 150_000)]\nstart = time.perf_counter()\nr = shared_users(today, yesterday)\nassert len(r) == 50_000 and r[0] == "u50000", "same result: sorted as text"\nassert time.perf_counter() - start < 5, "100,000 users each should take well under a second"',
        ),
    ],
    [
        "def shared_users(today, yesterday):\n    return sorted(u for u in set(today) if u in yesterday)\n",
        "def shared_users(today, yesterday):\n    seen = set(yesterday)\n    return sorted(u for u in today if u in seen)\n",
    ],
    [
        "x in some_list looks at every item until it finds x; x in some_set is a single hash lookup.",
        "set(today) & set(yesterday) gives the users in both, with duplicates gone.",
        "sorted() of a set returns a sorted list.",
    ],
    "Profiling tells you where the time goes; very often the answer is a membership test or lookup inside a loop, turning an O(n) job into O(n²). Converting to a set once costs O(n) and makes every later lookup O(1) on average. Note the second wrong answer: it is fast, but keeps duplicates from today, so the speed-up changed the result. A good optimisation keeps the old tests green, which is why the first test is the same check the slow version passed.",
    'def shared_users(today, yesterday):\n    """Sorted users present in both lists, each once."""\n    return sorted(u for u in today if u in yesterday)\n',
)

# ---------------------------------------------------------------- chapter 17
ex(
    "17.1",
    "Is the speed-up worth it? Amdahl's law",
    "Before rewriting part of a program in C or Rust, estimate what you will gain. If a fraction p of the run time is spent in the part you speed up by a factor s, Amdahl's law gives the whole program's speed-up: 1 / ((1 - p) + p / s).\n\n"
    "Specification:\n"
    "- speedup(p, s) returns that number. p must be from 0 to 1 and s greater than 0; otherwise raise ValueError.\n"
    "- worth_it(p, s, goal) returns True if speedup(p, s) is at least goal.\n"
    "- best_possible(p) returns the speed-up if that part took no time at all: 1 / (1 - p), or float('inf') when p is 1.\n\n"
    "Examples:\n- speedup(0.5, 2) returns 1.333... (halving half the work saves a quarter)\n- speedup(0.9, 10) returns 5.263...\n- best_possible(0.9) returns 10.0",
    'def speedup(p, s):\n    """Whole-program speed-up when a fraction p of the time gets s times faster."""\n    if not 0 <= p <= 1 or s <= 0:\n        raise ValueError("p must be between 0 and 1, and s positive")\n    return 1 / ((1 - p) + p / s)\n\n\ndef worth_it(p, s, goal):\n    return speedup(p, s) >= goal\n\n\ndef best_possible(p):\n    """The limit as s grows without bound."""\n    return float("inf") if p == 1 else 1 / (1 - p)\n',
    [
        (
            "Speed-ups",
            "assert abs(speedup(0.5, 2) - 4 / 3) < 1e-9\nassert abs(speedup(0.9, 10) - 1 / 0.19) < 1e-9\nassert speedup(0, 100) == 1, 'speeding up nothing changes nothing'\nassert speedup(1, 8) == 8, 'speeding up everything gives the full factor'",
        ),
        (
            "Worth it?",
            "assert worth_it(0.9, 10, 5) is True\nassert worth_it(0.2, 1000, 1.5) is False, 'only 20% of the time: at best 1.25x'\nassert worth_it(0.5, 2, 4 / 3) is True, 'exactly the goal counts'",
        ),
        (
            "The ceiling",
            "assert abs(best_possible(0.9) - 10) < 1e-9\nassert abs(best_possible(0.75) - 4) < 1e-9\nassert best_possible(1) == float('inf')\nassert best_possible(0) == 1",
        ),
        (
            "Bad inputs",
            "\n".join(
                raises(c, "ValueError", f"{c} should raise ValueError")
                for c in ["speedup(1.5, 2)", "speedup(-0.1, 2)", "speedup(0.5, 0)", "speedup(0.5, -3)"]
            ),
        ),
    ],
    [
        'def speedup(p, s):\n    if not 0 <= p <= 1 or s <= 0:\n        raise ValueError("bad input")\n    return 1 / (1 - p + p * s)\n\n\ndef worth_it(p, s, goal):\n    return speedup(p, s) >= goal\n\n\ndef best_possible(p):\n    return float("inf") if p == 1 else 1 / (1 - p)\n',
        'def speedup(p, s):\n    return 1 / ((1 - p) + p / s)\n\n\ndef worth_it(p, s, goal):\n    return speedup(p, s) >= goal\n\n\ndef best_possible(p):\n    return float("inf") if p == 1 else 1 / (1 - p)\n',
        'def speedup(p, s):\n    if not 0 <= p <= 1 or s <= 0:\n        raise ValueError("bad input")\n    return 1 / ((1 - p) + p / s)\n\n\ndef worth_it(p, s, goal):\n    return speedup(p, s) > goal\n\n\ndef best_possible(p):\n    return float("inf") if p == 1 else 1 / (1 - p)\n',
    ],
    [
        "Write the formula exactly: 1 / ((1 - p) + p / s). The part you do not touch still takes 1 - p of the old time.",
        "Check the inputs first: not 0 <= p <= 1 or s <= 0 means raise ValueError.",
        "best_possible is the same formula with p / s gone; handle p == 1 separately to avoid dividing by zero.",
    ],
    "Amdahl's law is why measuring comes before extending: if the profiler says 20% of the time is in the loop you want to write in C, even an infinitely fast version only makes the program 1.25 times faster. The part you do not optimise sets the ceiling. That is also why parallel code (lesson A09 in Track 2) stops scaling: the serial part becomes the bottleneck.",
    'def speedup(p, s):\n    """Whole-program speed-up when a fraction p of the time gets s times faster."""\n    pass\n\n\ndef worth_it(p, s, goal):\n    pass\n\n\ndef best_possible(p):\n    """The limit as s grows without bound."""\n    pass\n',
)

ex(
    "17.2",
    "Pack data the way C lays it out",
    "When Python talks to C code (with ctypes, or through a file or network format written in C), the data must have exactly the layout the C side expects. The struct module converts between Python values and such bytes.\n\n"
    "A C program stores readings as\n\n"
    "    struct reading { uint16_t sensor; int32_t value; char unit[4]; };\n\n"
    "packed with no padding, little-endian: 2 + 4 + 4 = 10 bytes.\n\n"
    "Specification:\n"
    "- pack_reading(sensor, value, unit) returns those 10 bytes. unit is text of at most 4 ASCII characters, padded with zero bytes; a longer unit raises ValueError.\n"
    "- unpack_readings(data) takes any number of such records back to back and returns a list of (sensor, value, unit) tuples, with the padding removed from unit. If the length is not a multiple of 10, raise ValueError.\n\n"
    'Example: pack_reading(7, -40, "C") returns b"\\x07\\x00\\xd8\\xff\\xff\\xffC\\x00\\x00\\x00".',
    'import struct\n\nFORMAT = "<Hi4s"  # little-endian, no padding: uint16, int32, 4 bytes\nSIZE = struct.calcsize(FORMAT)\n\n\ndef pack_reading(sensor, value, unit):\n    raw = unit.encode("ascii")\n    if len(raw) > 4:\n        raise ValueError("unit is at most 4 characters")\n    return struct.pack(FORMAT, sensor, value, raw)  # 4s pads with zero bytes\n\n\ndef unpack_readings(data):\n    if len(data) % SIZE:\n        raise ValueError(f"length must be a multiple of {SIZE}")\n    return [\n        (sensor, value, unit.rstrip(b"\\0").decode("ascii"))\n        for sensor, value, unit in struct.iter_unpack(FORMAT, data)\n    ]\n',
    [
        (
            "Packing",
            'assert pack_reading(7, -40, "C") == b"\\x07\\x00\\xd8\\xff\\xff\\xffC\\x00\\x00\\x00"\nassert len(pack_reading(65535, 2**31 - 1, "kPa")) == 10',
        ),
        (
            "Round trip",
            'data = pack_reading(1, 21, "C") + pack_reading(2, -5, "hPa") + pack_reading(300, 0, "")\nassert unpack_readings(data) == [(1, 21, "C"), (2, -5, "hPa"), (300, 0, "")]\nassert unpack_readings(b"") == []',
        ),
        (
            "Units of four characters",
            'assert unpack_readings(pack_reading(9, 1, "mbar")) == [(9, 1, "mbar")]\n'
            + raises(
                'pack_reading(9, 1, "volts")',
                "ValueError",
                "a unit longer than 4 characters raises ValueError",
            ),
        ),
        (
            "Wrong lengths",
            raises(
                'unpack_readings(b"\\x00" * 15)',
                "ValueError",
                "15 bytes is not a whole number of 10-byte records",
            )
            + "\n"
            + raises('unpack_readings(b"\\x00" * 9)', "ValueError", "9 bytes is too short"),
        ),
    ],
    [
        'import struct\n\nFORMAT = "Hi4s"\nSIZE = struct.calcsize(FORMAT)\n\n\ndef pack_reading(sensor, value, unit):\n    raw = unit.encode("ascii")\n    if len(raw) > 4:\n        raise ValueError("unit is at most 4 characters")\n    return struct.pack(FORMAT, sensor, value, raw)\n\n\ndef unpack_readings(data):\n    if len(data) % SIZE:\n        raise ValueError("bad length")\n    return [(s, v, u.rstrip(b"\\0").decode("ascii")) for s, v, u in struct.iter_unpack(FORMAT, data)]\n',
        'import struct\n\nFORMAT = "<Hi4s"\nSIZE = struct.calcsize(FORMAT)\n\n\ndef pack_reading(sensor, value, unit):\n    return struct.pack(FORMAT, sensor, value, unit.encode("ascii"))\n\n\ndef unpack_readings(data):\n    if len(data) % SIZE:\n        raise ValueError("bad length")\n    return [(s, v, u.rstrip(b"\\0").decode("ascii")) for s, v, u in struct.iter_unpack(FORMAT, data)]\n',
        'import struct\n\nFORMAT = "<Hi4s"\nSIZE = struct.calcsize(FORMAT)\n\n\ndef pack_reading(sensor, value, unit):\n    raw = unit.encode("ascii")\n    if len(raw) > 4:\n        raise ValueError("unit is at most 4 characters")\n    return struct.pack(FORMAT, sensor, value, raw)\n\n\ndef unpack_readings(data):\n    return [(s, v, u.decode("ascii")) for s, v, u in struct.iter_unpack(FORMAT, data)]\n',
    ],
    [
        'The format "<Hi4s" means: little-endian with no padding (<), unsigned 16-bit (H), signed 32-bit (i), 4 raw bytes (4s).',
        "struct.pack pads a 4s field with zero bytes but silently cuts a longer one, so check the length yourself first.",
        'struct.iter_unpack(FORMAT, data) walks records back to back; strip the zero bytes with rstrip(b"\\0") before decoding.',
    ],
    "Without the < prefix struct uses the computer's native layout, which adds 2 bytes of padding after the uint16 so the int32 starts on a 4-byte boundary, just as a C compiler would: 12 bytes instead of 10, and the C side reads garbage. Declaring byte order and packing explicitly is what file formats and network protocols do, and it is the same knowledge you need for ctypes.Structure (_pack_ = 1) when a C library expects a packed struct.",
    "import struct\n\n\ndef pack_reading(sensor, value, unit):\n    pass\n\n\ndef unpack_readings(data):\n    pass\n",
)

# ---------------------------------------------------------------- chapter 18
PYPROJECT = (
    '[project]\nname = "tea-timer"\nversion = "1.4.0"\nrequires-python = ">=3.12"\n'
    'dependencies = ["click>=8"]\n\n[project.scripts]\ntea = "tea_timer.cli:main"\n'
)

ex(
    "18.1",
    "Check a pyproject.toml",
    "Before building a package, a quick check of pyproject.toml catches the mistakes that make a build fail or an install misbehave. Python reads TOML with the standard library module tomllib.\n\n"
    'Specification: check_project(text) takes the text of a pyproject.toml and returns a dict {"name": ..., "version": ..., "scripts": {command: target}} if it is valid. Otherwise it raises ValueError with a message listing every problem found, joined with "; ".\n'
    "Problems to look for:\n"
    '- the text is not valid TOML ("not valid TOML", and stop there);\n'
    '- no [project] table ("no [project] table", and stop there);\n'
    '- project.name missing, or containing characters other than letters, digits, ".", "-" and "_" ("bad name");\n'
    '- project.version missing ("no version");\n'
    '- a script target without exactly one ":" between a module and a function ("bad script NAME").\n'
    "A missing [project.scripts] table means no scripts.\n\n"
    'Example: for a file with name = "tea-timer", version = "1.4.0" and tea = "tea_timer.cli:main" under [project.scripts], check_project returns {"name": "tea-timer", "version": "1.4.0", "scripts": {"tea": "tea_timer.cli:main"}}.',
    'import tomllib\n\n\ndef check_project(text):\n    """The name, version and scripts of a valid pyproject.toml; ValueError listing all problems otherwise."""\n    try:\n        data = tomllib.loads(text)\n    except tomllib.TOMLDecodeError:\n        raise ValueError("not valid TOML") from None\n    project = data.get("project")\n    if not isinstance(project, dict):\n        raise ValueError("no [project] table")\n    problems = []\n    name = project.get("name")\n    if not isinstance(name, str) or not name or not all(c.isalnum() or c in ".-_" for c in name):\n        problems.append("bad name")\n    if "version" not in project:\n        problems.append("no version")\n    scripts = project.get("scripts", {})\n    for command, target in scripts.items():\n        module, sep, func = target.partition(":")\n        if not sep or not module or not func or ":" in func:\n            problems.append(f"bad script {command}")\n    if problems:\n        raise ValueError("; ".join(problems))\n    return {"name": name, "version": project["version"], "scripts": dict(scripts)}\n',
    [
        (
            "A valid project",
            f'assert check_project({PYPROJECT!r}) == {{"name": "tea-timer", "version": "1.4.0", "scripts": {{"tea": "tea_timer.cli:main"}}}}\nassert check_project(\'[project]\\nname = "x"\\nversion = "0.1"\\n\') == {{"name": "x", "version": "0.1", "scripts": {{}}}}, "no scripts table means no scripts"',
        ),
        (
            "Broken files",
            "try:\n    check_project('[project\\nname = 1')\nexcept ValueError as e:\n    assert str(e) == 'not valid TOML', 'say not valid TOML: ' + str(e)\nelse:\n    raise AssertionError('invalid TOML raises ValueError')"
            + "\ntry:\n    check_project('[tool.black]\\nline-length = 88\\n')\nexcept ValueError as e:\n    assert str(e) == 'no [project] table', str(e)\nelse:\n    raise AssertionError('a file without [project] raises ValueError')",
        ),
        (
            "Every problem is listed",
            "try:\n    check_project('[project]\\nname = \"tea timer\"\\n[project.scripts]\\ntea = \"tea_timer.cli.main\"\\nok = \"a:b\"\\n')\nexcept ValueError as e:\n    assert str(e) == 'bad name; no version; bad script tea', str(e)\nelse:\n    raise AssertionError('three problems should raise ValueError')",
        ),
        (
            "Script targets",
            "for target in ('m:f', 'pkg.mod:main'):\n    check_project(f'[project]\\nname = \"x\"\\nversion = \"1\"\\n[project.scripts]\\nc = \"{target}\"\\n')\nfor target in (':f', 'm:', 'a:b:c', 'nothing'):\n"
            + "    "
            + raises(
                'check_project(f\'[project]\\nname = "x"\\nversion = "1"\\n[project.scripts]\\nc = "{target}"\\n\')',
                "ValueError",
                "a bad script target raises ValueError",
            ).replace("\n", "\n    "),
        ),
    ],
    [
        'import tomllib\n\n\ndef check_project(text):\n    data = tomllib.loads(text)\n    project = data.get("project")\n    if not isinstance(project, dict):\n        raise ValueError("no [project] table")\n    problems = []\n    name = project.get("name")\n    if not isinstance(name, str) or not name or not all(c.isalnum() or c in ".-_" for c in name):\n        problems.append("bad name")\n    if "version" not in project:\n        problems.append("no version")\n    scripts = project.get("scripts", {})\n    for command, target in scripts.items():\n        module, sep, func = target.partition(":")\n        if not sep or not module or not func or ":" in func:\n            problems.append(f"bad script {command}")\n    if problems:\n        raise ValueError("; ".join(problems))\n    return {"name": name, "version": project["version"], "scripts": dict(scripts)}\n',
        'import tomllib\n\n\ndef check_project(text):\n    try:\n        data = tomllib.loads(text)\n    except tomllib.TOMLDecodeError:\n        raise ValueError("not valid TOML") from None\n    project = data.get("project")\n    if not isinstance(project, dict):\n        raise ValueError("no [project] table")\n    name = project.get("name")\n    if not isinstance(name, str) or not name or not all(c.isalnum() or c in ".-_" for c in name):\n        raise ValueError("bad name")\n    if "version" not in project:\n        raise ValueError("no version")\n    scripts = project.get("scripts", {})\n    for command, target in scripts.items():\n        module, sep, func = target.partition(":")\n        if not sep or not module or not func or ":" in func:\n            raise ValueError(f"bad script {command}")\n    return {"name": name, "version": project["version"], "scripts": dict(scripts)}\n',
        'import tomllib\n\n\ndef check_project(text):\n    try:\n        data = tomllib.loads(text)\n    except tomllib.TOMLDecodeError:\n        raise ValueError("not valid TOML") from None\n    project = data.get("project")\n    if not isinstance(project, dict):\n        raise ValueError("no [project] table")\n    problems = []\n    name = project.get("name")\n    if not isinstance(name, str) or not name or not all(c.isalnum() or c in ".-_" for c in name):\n        problems.append("bad name")\n    if "version" not in project:\n        problems.append("no version")\n    scripts = project.get("scripts", {})\n    for command, target in scripts.items():\n        if ":" not in target:\n            problems.append(f"bad script {command}")\n    if problems:\n        raise ValueError("; ".join(problems))\n    return {"name": name, "version": project["version"], "scripts": dict(scripts)}\n',
    ],
    [
        "tomllib.loads(text) parses the text into dicts and lists; catch tomllib.TOMLDecodeError around it.",
        "Collect problems in a list instead of raising at the first one, then raise ValueError('; '.join(problems)) at the end if there are any.",
        'target.partition(":") gives (module, ":", function); check that both sides are non-empty and that the function part has no further ":".',
    ],
    "Reporting every problem at once saves round trips: fixing one error only to meet the next is the frustrating experience this check avoids, and real validators such as validate-pyproject work the same way. The script check matches what pip does when it creates the tea command: it imports tea_timer.cli and calls main, so a dot where the colon should be gives an installed command that crashes on first use.",
    'import tomllib\n\n\ndef check_project(text):\n    """The name, version and scripts of a valid pyproject.toml; ValueError listing all problems otherwise."""\n    pass\n',
)

ex(
    "18.2",
    "Version bumps and wheel names",
    "Releasing a package means choosing the next version number and building a wheel whose file name follows a fixed pattern.\n\n"
    "Specification:\n"
    '- bump(version, part) takes a version of the form MAJOR.MINOR.PATCH (three non-negative whole numbers) and part, one of "major", "minor" or "patch", and returns the next version: a major bump resets minor and patch to 0, a minor bump resets patch. Anything else raises ValueError.\n'
    '- wheel_name(name, version) returns the file name of a pure-Python wheel: the name with every run of "-", "_" and "." replaced by a single "_" and lower-cased, then "-", the version, and "-py3-none-any.whl".\n\n'
    'Examples:\n- bump("1.4.2", "minor") returns "1.5.0"\n- bump("1.4.2", "major") returns "2.0.0"\n- wheel_name("Tea-Timer", "1.5.0") returns "tea_timer-1.5.0-py3-none-any.whl"',
    'def bump(version, part):\n    """The next MAJOR.MINOR.PATCH version."""\n    pieces = version.split(".")\n    if len(pieces) != 3 or not all(p.isdigit() for p in pieces):\n        raise ValueError(f"not a MAJOR.MINOR.PATCH version: {version!r}")\n    major, minor, patch = (int(p) for p in pieces)\n    if part == "major":\n        return f"{major + 1}.0.0"\n    if part == "minor":\n        return f"{major}.{minor + 1}.0"\n    if part == "patch":\n        return f"{major}.{minor}.{patch + 1}"\n    raise ValueError(f"part must be major, minor or patch, not {part!r}")\n\n\ndef wheel_name(name, version):\n    """The file name of a pure-Python wheel."""\n    normal, last_sep = "", False\n    for ch in name.lower():\n        if ch in "-_.":\n            if not last_sep:\n                normal += "_"\n            last_sep = True\n        else:\n            normal += ch\n            last_sep = False\n    return f"{normal}-{version}-py3-none-any.whl"\n',
    [
        (
            "Bumps",
            'assert bump("1.4.2", "patch") == "1.4.3"\nassert bump("1.4.2", "minor") == "1.5.0"\nassert bump("1.4.2", "major") == "2.0.0"\nassert bump("0.9.9", "patch") == "0.9.10", "numbers, not digits: 9 + 1 is 10"\nassert bump("0.0.0", "minor") == "0.1.0"',
        ),
        (
            "Bad versions and parts",
            "\n".join(
                raises(c, "ValueError", f"{c} should raise ValueError")
                for c in [
                    'bump("1.4", "patch")',
                    'bump("1.4.2.1", "patch")',
                    'bump("1.x.2", "patch")',
                    'bump("1.-4.2", "minor")',
                    'bump("1.4.2", "micro")',
                ]
            ),
        ),
        (
            "Wheel names",
            'assert wheel_name("Tea-Timer", "1.5.0") == "tea_timer-1.5.0-py3-none-any.whl"\nassert wheel_name("my.cool__pkg", "0.1.0") == "my_cool_pkg-0.1.0-py3-none-any.whl"\nassert wheel_name("plain", "2.0.0") == "plain-2.0.0-py3-none-any.whl"',
        ),
    ],
    [
        'def bump(version, part):\n    major, minor, patch = (int(p) for p in version.split("."))\n    if part == "major":\n        return f"{major + 1}.0.0"\n    if part == "minor":\n        return f"{major}.{minor + 1}.0"\n    if part == "patch":\n        return f"{major}.{minor}.{patch + 1}"\n    raise ValueError(part)\n\n\ndef wheel_name(name, version):\n    normal, last_sep = "", False\n    for ch in name.lower():\n        if ch in "-_.":\n            if not last_sep:\n                normal += "_"\n            last_sep = True\n        else:\n            normal += ch\n            last_sep = False\n    return f"{normal}-{version}-py3-none-any.whl"\n',
        'def bump(version, part):\n    pieces = version.split(".")\n    if len(pieces) != 3 or not all(p.isdigit() for p in pieces):\n        raise ValueError(version)\n    major, minor, patch = (int(p) for p in pieces)\n    if part == "major":\n        return f"{major + 1}.{minor}.{patch}"\n    if part == "minor":\n        return f"{major}.{minor + 1}.{patch}"\n    if part == "patch":\n        return f"{major}.{minor}.{patch + 1}"\n    raise ValueError(part)\n\n\ndef wheel_name(name, version):\n    normal, last_sep = "", False\n    for ch in name.lower():\n        if ch in "-_.":\n            if not last_sep:\n                normal += "_"\n            last_sep = True\n        else:\n            normal += ch\n            last_sep = False\n    return f"{normal}-{version}-py3-none-any.whl"\n',
        'def bump(version, part):\n    pieces = version.split(".")\n    if len(pieces) != 3 or not all(p.isdigit() for p in pieces):\n        raise ValueError(version)\n    major, minor, patch = (int(p) for p in pieces)\n    if part == "major":\n        return f"{major + 1}.0.0"\n    if part == "minor":\n        return f"{major}.{minor + 1}.0"\n    if part == "patch":\n        return f"{major}.{minor}.{patch + 1}"\n    raise ValueError(part)\n\n\ndef wheel_name(name, version):\n    return f"{name.replace(\'-\', \'_\')}-{version}-py3-none-any.whl"\n',
    ],
    [
        'Split on "." and check there are exactly three pieces, each made only of digits (str.isdigit()), before converting with int.',
        'A major bump gives f"{major + 1}.0.0"; a minor bump resets only the patch.',
        "For the wheel name, walk the lower-cased name and write one _ for each run of -, _ and . characters.",
    ],
    'Semantic versioning tells users what to expect: a patch release fixes bugs, a minor one adds features without breaking anything, a major one may break existing code, so the lower numbers reset. Comparing versions as text goes wrong for the same reason this exercise tests 0.9.9 → 0.9.10: as text, "0.9.10" sorts before "0.9.9". Wheel names follow the binary distribution format, where the name is normalised so that Tea-Timer, tea_timer and tea.timer are recognised as the same project.',
    'def bump(version, part):\n    """The next MAJOR.MINOR.PATCH version."""\n    pass\n\n\ndef wheel_name(name, version):\n    """The file name of a pure-Python wheel."""\n    pass\n',
)

# ---------------------------------------------------------------- chapter 19
ex(
    "19.1",
    "A command table you can grow",
    "Python makes it easy to start rough and stay flexible. One habit that helps: instead of a long if/elif chain, keep commands in a dict that maps a name to a function, so a new command is one new entry.\n\n"
    "Specification: run(lines) processes a list of commands for a counter that starts at 0, and returns the list of lines printed.\n"
    '- "add N" and "sub N" change the counter by the whole number N; "show" prints the counter as text; "reset" sets it to 0.\n'
    "- Commands are matched case-insensitively and surrounding spaces are ignored; empty lines are skipped.\n"
    '- An unknown command prints "unknown: WORD", and a missing or non-numeric N prints "bad number: LINE"; processing continues either way.\n'
    "- Keep the commands in a dict COMMANDS mapping each name to a function.\n\n"
    'Example: run(["add 5", "sub 2", "show", "jump", "show"]) returns ["3", "unknown: jump", "3"].',
    'def _add(n, arg):\n    return n + int(arg)\n\n\ndef _sub(n, arg):\n    return n - int(arg)\n\n\ndef _reset(n, arg):\n    return 0\n\n\n# name -> (function taking (counter, argument) and returning the new counter, needs a number?)\nCOMMANDS = {"add": (_add, True), "sub": (_sub, True), "reset": (_reset, False)}\n\n\ndef run(lines):\n    """Run counter commands; return what was printed."""\n    counter, printed = 0, []\n    for line in lines:\n        words = line.strip().split()\n        if not words:\n            continue\n        name, arg = words[0].lower(), (words[1] if len(words) > 1 else "")\n        if name == "show":\n            printed.append(str(counter))\n        elif name not in COMMANDS:\n            printed.append(f"unknown: {words[0]}")\n        else:\n            func, needs_number = COMMANDS[name]\n            if needs_number and not arg.lstrip("-").isdigit():\n                printed.append(f"bad number: {line.strip()}")\n            else:\n                counter = func(counter, arg)\n    return printed\n',
    [
        (
            "Counting",
            'assert run(["add 5", "sub 2", "show"]) == ["3"]\nassert run(["add 10", "reset", "add 1", "show"]) == ["1"]\nassert run(["sub 4", "show", "add -6", "show"]) == ["-4", "-10"], "negative numbers work"',
        ),
        ("Case, spaces and blank lines", 'assert run(["  ADD 2 ", "", "Show"]) == ["2"]'),
        (
            "Mistakes are reported and skipped",
            'assert run(["add 5", "jump", "show"]) == ["unknown: jump", "5"]\nassert run(["add", "add x", "add 1", "show"]) == ["bad number: add", "bad number: add x", "1"]',
        ),
        (
            "A dict of commands",
            'assert isinstance(COMMANDS, dict) and {"add", "sub", "reset"} <= set(COMMANDS), "keep add, sub and reset in a dict called COMMANDS"',
        ),
    ],
    [
        'COMMANDS = {}\n\n\ndef run(lines):\n    counter, printed = 0, []\n    for line in lines:\n        words = line.strip().split()\n        if not words:\n            continue\n        name = words[0].lower()\n        if name == "show":\n            printed.append(str(counter))\n        elif name == "add":\n            counter += int(words[1])\n        elif name == "sub":\n            counter -= int(words[1])\n        elif name == "reset":\n            counter = 0\n        else:\n            printed.append(f"unknown: {words[0]}")\n    return printed\n',
        'def _add(n, arg):\n    return n + int(arg)\n\n\ndef _sub(n, arg):\n    return n - int(arg)\n\n\ndef _reset(n, arg):\n    return 0\n\n\nCOMMANDS = {"add": (_add, True), "sub": (_sub, True), "reset": (_reset, False)}\n\n\ndef run(lines):\n    counter, printed = 0, []\n    for line in lines:\n        words = line.split()\n        if not words:\n            continue\n        name, arg = words[0], (words[1] if len(words) > 1 else "")\n        if name == "show":\n            printed.append(str(counter))\n        elif name not in COMMANDS:\n            printed.append(f"unknown: {words[0]}")\n        else:\n            func, needs_number = COMMANDS[name]\n            if needs_number and not arg.lstrip("-").isdigit():\n                printed.append(f"bad number: {line.strip()}")\n            else:\n                counter = func(counter, arg)\n    return printed\n',
    ],
    [
        "Write one small function per command, each taking the counter and the argument text and returning the new counter.",
        'COMMANDS = {"add": ..., "sub": ..., "reset": ...}; look the name up with in, and call the function you find.',
        'Check the number before converting: arg.lstrip("-").isdigit() accepts 5 and -6 but not x or an empty string.',
    ],
    "A dispatch table turns adding a command into adding a dict entry, and the same table can drive a help message or tab completion. It is the shape of many real programs: the subcommands of git or pip, the routes of a web framework (lesson 15.2), the handlers of a chat server. Keeping each command a small function also makes each one testable on its own, which matters once the rough prototype starts to grow.",
    'COMMANDS = {}\n\n\ndef run(lines):\n    """Run counter commands; return what was printed."""\n    pass\n',
)

ex(
    "19.2",
    "Settings with defaults and checks",
    "Read an application's settings from an INI file with configparser, falling back to defaults and refusing bad values.\n\n"
    "Specification: load_settings(text) reads INI text and returns a dict with exactly these keys, from the [server] section:\n"
    '- host: text, default "127.0.0.1"\n'
    "- port: a whole number from 1 to 65535, default 8080\n"
    "- debug: a boolean, default False (configparser accepts yes/no, on/off, true/false, 1/0)\n"
    "- workers: a whole number of at least 1, default 4\n"
    "A missing [server] section or missing keys use the defaults. A value of the wrong type or out of range raises ValueError whose message names the key. Keys other than these are ignored.\n\n"
    'Example: load_settings("[server]\\nport = 9000\\ndebug = yes\\n") returns {"host": "127.0.0.1", "port": 9000, "debug": True, "workers": 4}.',
    'import configparser\n\nDEFAULTS = {"host": "127.0.0.1", "port": "8080", "debug": "no", "workers": "4"}\n\n\ndef load_settings(text):\n    """The [server] settings, with defaults filled in and every value checked."""\n    parser = configparser.ConfigParser()\n    parser.read_dict({"server": DEFAULTS})\n    parser.read_string(text)\n    server = parser["server"]\n    try:\n        port = server.getint("port")\n    except ValueError:\n        raise ValueError("port must be a whole number") from None\n    if not 1 <= port <= 65535:\n        raise ValueError("port must be from 1 to 65535")\n    try:\n        workers = server.getint("workers")\n    except ValueError:\n        raise ValueError("workers must be a whole number") from None\n    if workers < 1:\n        raise ValueError("workers must be at least 1")\n    try:\n        debug = server.getboolean("debug")\n    except ValueError:\n        raise ValueError("debug must be yes or no") from None\n    return {"host": server.get("host"), "port": port, "debug": debug, "workers": workers}\n',
    [
        (
            "Values from the file",
            'assert load_settings("[server]\\nhost = 0.0.0.0\\nport = 9000\\ndebug = yes\\nworkers = 8\\n") == {"host": "0.0.0.0", "port": 9000, "debug": True, "workers": 8}',
        ),
        (
            "Defaults",
            'd = {"host": "127.0.0.1", "port": 8080, "debug": False, "workers": 4}\nassert load_settings("") == d, "an empty file gives every default"\nassert load_settings("[other]\\nx = 1\\n") == d, "no [server] section gives every default"\nassert load_settings("[server]\\nport = 9000\\ndebug = on\\n") == dict(d, port=9000, debug=True)\nassert load_settings("[server]\\ncolour = blue\\n") == d, "unknown keys are ignored"',
        ),
        (
            "Bad values name the key",
            "\n".join(
                f"try:\n    load_settings({t!r})\nexcept ValueError as e:\n    assert {key!r} in str(e), f'the message should name {key}: {{e}}'\nelse:\n    raise AssertionError({t!r} + ' should raise ValueError')"
                for t, key in [
                    ("[server]\nport = abc\n", "port"),
                    ("[server]\nport = 70000\n", "port"),
                    ("[server]\nport = 0\n", "port"),
                    ("[server]\nworkers = 0\n", "workers"),
                    ("[server]\ndebug = maybe\n", "debug"),
                ]
            ),
        ),
    ],
    [
        'import configparser\n\n\ndef load_settings(text):\n    parser = configparser.ConfigParser()\n    parser.read_string(text)\n    server = parser["server"]\n    return {"host": server.get("host"), "port": server.getint("port"), "debug": server.getboolean("debug"), "workers": server.getint("workers")}\n',
        'import configparser\n\nDEFAULTS = {"host": "127.0.0.1", "port": "8080", "debug": "no", "workers": "4"}\n\n\ndef load_settings(text):\n    parser = configparser.ConfigParser()\n    parser.read_dict({"server": DEFAULTS})\n    parser.read_string(text)\n    server = parser["server"]\n    return {"host": server.get("host"), "port": server.getint("port"), "debug": server.getboolean("debug"), "workers": server.getint("workers")}\n',
        'import configparser\n\nDEFAULTS = {"host": "127.0.0.1", "port": "8080", "debug": "no", "workers": "4"}\n\n\ndef load_settings(text):\n    parser = configparser.ConfigParser()\n    parser.read_dict({"server": DEFAULTS})\n    parser.read_string(text)\n    server = parser["server"]\n    port = server.getint("port")\n    if not 1 <= port <= 65535:\n        raise ValueError("port must be from 1 to 65535")\n    return {"host": server.get("host"), "port": port, "debug": server.get("debug") == "yes", "workers": server.getint("workers")}\n',
    ],
    [
        'Load the defaults first with parser.read_dict({"server": DEFAULTS}) (all values as text), then parser.read_string(text) on top: the file overrides what it sets.',
        'section.getint("port") and section.getboolean("debug") convert the text and raise ValueError on bad input.',
        "Wrap each conversion in try/except ValueError and raise a new ValueError that names the key; then check the ranges.",
    ],
    "Checking settings once at start-up, with messages that name the key, turns a confusing crash an hour later into an immediate, fixable error. Reading defaults into the parser first means there is one place that lists every setting and its default, and getboolean already understands the yes/no, on/off spellings people actually write in config files.",
    'import configparser\n\n\ndef load_settings(text):\n    """The [server] settings, with defaults filled in and every value checked."""\n    pass\n',
)

LOG_CAPTURE = (
    "import logging\n"
    "class _Keep(logging.Handler):\n"
    "    def __init__(self):\n"
    "        super().__init__()\n"
    "        self.records = []\n"
    "    def emit(self, record):\n"
    "        self.records.append((record.levelname, record.getMessage()))\n"
    "log = logging.getLogger('orders-test')\n"
    "log.handlers[:] = []\n"
    "keep = _Keep()\n"
    "log.addHandler(keep)\n"
    "log.setLevel(logging.DEBUG)\n"
    "log.propagate = False\n"
)

ex(
    "19.3",
    "Log at the right level",
    "Replace print with logging in an order-processing function, using the level that fits each event.\n\n"
    "Specification: process(orders, log) takes a list of (item, quantity, price_cents) tuples and a logging.Logger, and returns the total in cents of the valid orders.\n"
    '- For each valid order (quantity at least 1), log at INFO: "ITEM x QUANTITY = TOTAL" with the line total in cents.\n'
    '- A quantity of 0 is skipped with a WARNING: "ITEM: quantity 0, skipped".\n'
    '- A negative quantity is skipped with an ERROR: "ITEM: negative quantity Q".\n'
    '- At the end, log at DEBUG: "processed N orders, total T" where N counts every order seen.\n'
    "- Use the logger you are given; print nothing.\n\n"
    'Example: process([("tea", 2, 350), ("cake", 0, 400)], log) returns 700 and logs INFO "tea x 2 = 700", WARNING "cake: quantity 0, skipped" and DEBUG "processed 2 orders, total 700".',
    'def process(orders, log):\n    """Total of the valid orders, logging each one at a fitting level."""\n    total = 0\n    for item, quantity, price in orders:\n        if quantity == 0:\n            log.warning("%s: quantity 0, skipped", item)\n        elif quantity < 0:\n            log.error("%s: negative quantity %d", item, quantity)\n        else:\n            line = quantity * price\n            total += line\n            log.info("%s x %d = %d", item, quantity, line)\n    log.debug("processed %d orders, total %d", len(orders), total)\n    return total\n',
    [
        (
            "Totals and levels",
            LOG_CAPTURE
            + 'assert process([("tea", 2, 350), ("cake", 0, 400)], log) == 700\nassert keep.records == [("INFO", "tea x 2 = 700"), ("WARNING", "cake: quantity 0, skipped"), ("DEBUG", "processed 2 orders, total 700")], keep.records',
        ),
        (
            "Negative quantities are errors",
            LOG_CAPTURE
            + 'assert process([("pen", -3, 99), ("ink", 1, 500)], log) == 500\nassert keep.records[0] == ("ERROR", "pen: negative quantity -3"), keep.records\nassert keep.records[-1] == ("DEBUG", "processed 2 orders, total 500")',
        ),
        (
            "No orders",
            LOG_CAPTURE
            + 'assert process([], log) == 0\nassert keep.records == [("DEBUG", "processed 0 orders, total 0")]',
        ),
        (
            "Nothing printed",
            LOG_CAPTURE
            + 'assert process([("tea", 1, 1)], log) == 1\np = rerun(source=code + "\\nimport logging\\nprocess([(\'tea\', 1, 1)], logging.getLogger(\'quiet\'))\\n")\nassert p.strip() == "", "use the logger, not print: " + p',
        ),
    ],
    [
        'def process(orders, log):\n    total = 0\n    for item, quantity, price in orders:\n        if quantity == 0:\n            print(f"{item}: quantity 0, skipped")\n        elif quantity < 0:\n            print(f"{item}: negative quantity {quantity}")\n        else:\n            line = quantity * price\n            total += line\n            print(f"{item} x {quantity} = {line}")\n    return total\n',
        'def process(orders, log):\n    total = 0\n    for item, quantity, price in orders:\n        if quantity <= 0:\n            log.warning("%s: quantity 0, skipped", item)\n        else:\n            line = quantity * price\n            total += line\n            log.info("%s x %d = %d", item, quantity, line)\n    log.debug("processed %d orders, total %d", len(orders), total)\n    return total\n',
        'def process(orders, log):\n    total = 0\n    for item, quantity, price in orders:\n        if quantity == 0:\n            log.warning("%s: quantity 0, skipped", item)\n        elif quantity < 0:\n            log.error("%s: negative quantity %d", item, quantity)\n        else:\n            line = quantity * price\n            total += line\n            log.info("%s x %d = %d", item, quantity, line)\n    log.info("processed %d orders, total %d", len(orders), total)\n    return total\n',
    ],
    [
        "log.info, log.warning, log.error and log.debug each log at their level.",
        'Pass values as arguments rather than building the text yourself: log.info("%s x %d = %d", item, quantity, line).',
        "Check quantity == 0 before quantity < 0, and log the summary after the loop with len(orders).",
    ],
    "Levels let the person running the program choose how much to see: a production server might show WARNING and above, while you debug with DEBUG on, without touching the code. Passing the values as arguments (lazy formatting) means the message is only built if that level is enabled, and log tools can group identical messages. The function takes the logger as a parameter, which is what made it testable here: the test hands in a logger with a handler that keeps every record.",
    'def process(orders, log):\n    """Total of the valid orders, logging each one at a fitting level."""\n    pass\n',
)

for _eid, _bads in BAD.items():
    for _i, _b in enumerate(_bads):
        assert _b != SOLUTIONS[_eid], f"{_eid} bad#{_i} is identical to the solution"
