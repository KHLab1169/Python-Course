"""Hidden tests for exercise 13.2a, "Import a CSV".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('All foods loaded, without the header', setup="open('foods.csv', 'w').write('name,calories\\napple,95\\nbanana,105\\nbagel,245\\nyogurt,150\\nalmonds,165\\n')")
def test_all_foods_loaded_without_the_header():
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
    import csv
    with open('foods.csv') as f:
        data = list(csv.reader(f))[1:]
    ok = False
    for c in connections():
        for t in tables(c):
            try:
                rows = c.execute(f'SELECT * FROM {t}').fetchall()
            except Exception:
                continue
            names = [str(r[0]).lower() for r in rows]
            if len(rows) == len(data) and 'apple' in names and 'name' not in names:
                ok = True
    assert ok, 'Load every data row from foods.csv into a table (skip the header row)'


@case('Calories stored as numbers', setup="open('foods.csv', 'w').write('name,calories\\napple,95\\nbanana,105\\nbagel,245\\nyogurt,150\\nalmonds,165\\n')")
def test_calories_stored_as_numbers():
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
    ok = False
    for c in connections():
        for t in tables(c):
            try:
                rows = c.execute(f'SELECT * FROM {t}').fetchall()
            except Exception:
                continue
            if rows and any(isinstance(v, int) for r in rows for v in r):
                ok = True
    assert ok, 'Convert calories with int() before inserting, so they are stored as numbers'
