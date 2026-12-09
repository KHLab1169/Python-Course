"""Hidden tests for exercise 13.1b, "Safe search".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case("Finds an author's books", stdin='Nobody\n')
def test_finds_an_author_s_books():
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
    conns = connections()
    author = None
    for c in conns:
        for t in tables(c):
            try:
                row = c.execute(f'SELECT author, title FROM {t} LIMIT 1').fetchone()
            except Exception:
                continue
            if row:
                author, title = row
    assert author is not None, 'Your program should keep the books table from the starter, with its rows, ' \
        'so there is something to search'
    o = rerun(author + '\n')
    assert title in o, f'Searching for {author} should print their books, such as {title}'


@case('Injection text finds nothing', stdin="x' OR '1'='1\n")
def test_injection_text_finds_nothing():
    import re
    assert not re.findall(r'\b(1[0-9]\d\d|20\d\d)\b', out), "Typing x' OR '1'='1 should match no books. Use a ? placeholder instead of putting the text into the SQL"
