"""Hidden tests for exercise P7.1b, "Threaded print".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every message, under its parent', setup='\nimport sqlite3\ndef board(rows):\n    """Make board.db with (subject, sender, text, reply_to) rows, numbered from 1."""\n    with sqlite3.connect("board.db") as conn:\n        conn.execute("""CREATE TABLE messages (id INTEGER PRIMARY KEY AUTOINCREMENT, subject TEXT NOT NULL, sender TEXT NOT NULL,\n            text TEXT NOT NULL, reply_to INTEGER REFERENCES messages(id), created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")\n        conn.executemany("INSERT INTO messages (subject, sender, text, reply_to) VALUES (?, ?, ?, ?)", rows)\n    conn.close()\nboard([("Teapots", "Ana", "Which one?", None), ("Cups", "Ben", "Big ones", None), ("The blue one", "Cy", "Blue!", 1), ("Why blue", "Ana", "Tell me", 3), ("Mugs instead", "Dee", "Mugs", 2), ("It is pretty", "Cy", "So pretty", 4)])\n')
def test_every_message_under_its_parent():
    place = {}
    for subject in ("Teapots", "The blue one", "Why blue", "It is pretty", "Cups", "Mugs instead"):
        found = [(n, line.index(subject)) for n, line in enumerate(out.splitlines()) if subject in line]
        assert len(found) == 1, f"The message {subject!r} should be printed once, but it was printed {len(found)} times"
        place[subject] = found[0]

    order = [s for s, n in sorted(place.items(), key=lambda item: item[1][0])]
    assert order == ["Teapots", "The blue one", "Why blue", "It is pretty", "Cups", "Mugs instead"], f"The messages came in the order {order}"


@case('Replies are indented', setup='\nimport sqlite3\ndef board(rows):\n    """Make board.db with (subject, sender, text, reply_to) rows, numbered from 1."""\n    with sqlite3.connect("board.db") as conn:\n        conn.execute("""CREATE TABLE messages (id INTEGER PRIMARY KEY AUTOINCREMENT, subject TEXT NOT NULL, sender TEXT NOT NULL,\n            text TEXT NOT NULL, reply_to INTEGER REFERENCES messages(id), created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")\n        conn.executemany("INSERT INTO messages (subject, sender, text, reply_to) VALUES (?, ?, ?, ?)", rows)\n    conn.close()\nboard([("Teapots", "Ana", "Which one?", None), ("Cups", "Ben", "Big ones", None), ("The blue one", "Cy", "Blue!", 1), ("Why blue", "Ana", "Tell me", 3), ("Mugs instead", "Dee", "Mugs", 2), ("It is pretty", "Cy", "So pretty", 4)])\n')
def test_replies_are_indented():
    place = {}
    for subject in ("Teapots", "The blue one", "Why blue", "It is pretty", "Cups", "Mugs instead"):
        found = [(n, line.index(subject)) for n, line in enumerate(out.splitlines()) if subject in line]
        assert len(found) == 1, f"The message {subject!r} should be printed once, but it was printed {len(found)} times"
        place[subject] = found[0]

    for child, parent in [("The blue one", "Teapots"), ("Why blue", "The blue one"), ("It is pretty", "Why blue"), ("Mugs instead", "Cups")]:
        assert place[child][1] > place[parent][1], f"{child!r} is a reply to {parent!r}, so it should be indented further"
    assert place["Cups"][1] == place["Teapots"][1], "Two messages that start a thread have the same indentation"
