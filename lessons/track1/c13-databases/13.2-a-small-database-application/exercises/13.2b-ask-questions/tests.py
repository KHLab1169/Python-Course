"""Hidden tests for exercise 13.2b, "Ask questions".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Lists foods under a limit', stdin='1\n120\n4\n', setup="import sqlite3\nc = sqlite3.connect('foods.db')\nc.execute('CREATE TABLE IF NOT EXISTS foods (name TEXT, calories INTEGER)')\nc.executemany('INSERT INTO foods VALUES (?, ?)', [('apple', 95), ('banana', 105), ('bagel', 245), ('yogurt', 150)])\nc.commit()\nc.close()")
def test_lists_foods_under_a_limit():
    low = out.lower()
    assert 'apple' in low and 'banana' in low, 'Option 1 with limit 120 should list apple and banana'
    assert 'bagel' not in low, 'Option 1 with limit 120 should not list bagel (245)'


@case('Searches by part of a name', stdin='2\nag\n4\n', setup="import sqlite3\nc = sqlite3.connect('foods.db')\nc.execute('CREATE TABLE IF NOT EXISTS foods (name TEXT, calories INTEGER)')\nc.executemany('INSERT INTO foods VALUES (?, ?)', [('apple', 95), ('banana', 105), ('bagel', 245), ('yogurt', 150)])\nc.commit()\nc.close()")
def test_searches_by_part_of_a_name():
    low = out.lower()
    assert 'bagel' in low and 'apple' not in low, "Option 2 with 'ag' should find bagel (use LIKE with % around the text)"


@case('Adds a food', stdin='3\nkiwi\n42\n1\n50\n4\n', setup="import sqlite3\nc = sqlite3.connect('foods.db')\nc.execute('CREATE TABLE IF NOT EXISTS foods (name TEXT, calories INTEGER)')\nc.executemany('INSERT INTO foods VALUES (?, ?)', [('apple', 95), ('banana', 105), ('bagel', 245), ('yogurt', 150)])\nc.commit()\nc.close()")
def test_adds_a_food():
    assert 'kiwi' in out.lower(), 'Option 3 should add a food, and option 1 should then list it'
