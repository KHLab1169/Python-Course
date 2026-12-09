"""Hidden tests for exercise 13.1a, "Create and fill".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Prints five books')
def test_prints_five_books():
    import re
    years = re.findall(r'\b(1[0-9]\d\d|20\d\d)\b', out)
    assert len(years) >= 5, 'Insert five books and print every row, including the year'


@case('Uses a books table')
def test_uses_a_books_table():
    import sqlite3, glob
    def connections():
        cs = [v for v in ns.values() if isinstance(v, sqlite3.Connection)]
        live = []
        for c in cs:
            try:
                c.execute('SELECT 1')
                live.append(c)
            except Exception:
                pass
        return live + [sqlite3.connect(p) for p in glob.glob('*.db') + glob.glob('*.sqlite*')]
    def tables(c):
        return [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")]
    found = False
    for c in connections():
        for t in tables(c):
            if 'book' in t.lower():
                cols = [r[1].lower() for r in c.execute(f'PRAGMA table_info({t})')]
                n = c.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]
                if {'title', 'author', 'year'} <= set(cols) and n >= 5:
                    found = True
    assert found, 'Create a books table with title, author and year columns holding five books (keep the connection open or save to a .db file)'
