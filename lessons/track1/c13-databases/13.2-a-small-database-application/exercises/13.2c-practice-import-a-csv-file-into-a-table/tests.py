"""Hidden tests for exercise 13.2c, "Practice: Import a CSV file into a table".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Imports the good rows')
def test_imports_the_good_rows():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    open('s.csv', 'w', encoding='utf-8').write('name,score\nada,90\nbob,abc\ncy,75\n')
    assert import_scores(conn, 's.csv') == 2
    assert sorted(conn.execute('SELECT name, score FROM scores').fetchall()) == [('ada', 90), ('cy', 75)]


@case('Skips bad names and scores')
def test_skips_bad_names_and_scores():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    open('s.csv', 'w', encoding='utf-8').write('name,score\n  ,50\ndee,101\neve,-3\nfay,7.5\ngus, 100 \nhal,0\n')
    assert import_scores(conn, 's.csv') == 2, 'only gus (100, spaces stripped) and hal (0) are good'
    assert sorted(conn.execute('SELECT name, score FROM scores').fetchall()) == [('gus', 100), ('hal', 0)]


@case('A score int() cannot read')
def test_a_score_int_cannot_read():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    open('s.csv', 'w', encoding='utf-8').write('name,score\nada,\u00b2\nbo,40\n')
    assert import_scores(conn, 's.csv') == 1, 'skip a score such as \u00b2: isdigit() accepts it, but int() refuses it'


@case('The best score, ties by name')
def test_the_best_score_ties_by_name():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    open('s.csv', 'w', encoding='utf-8').write('name,score\nzed,88\namy,88\nbo,12\n')
    import_scores(conn, 's.csv')
    assert best(conn) == ('amy', 88)


@case('An empty table and a second import')
def test_an_empty_table_and_a_second_import():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    open('s.csv', 'w', encoding='utf-8').write('name,score\n')
    assert import_scores(conn, 's.csv') == 0
    assert best(conn) is None
    open('t.csv', 'w', encoding='utf-8').write('name,score\nkim,60\n')
    assert import_scores(conn, 't.csv') == 1, 'importing again adds to the same table'
    assert best(conn) == ('kim', 60)


@case('Committed')
def test_committed():
    import sqlite3, os
    if os.path.exists('db.sqlite'):
        os.remove('db.sqlite')
    conn = sqlite3.connect('db.sqlite')
    open('s.csv', 'w', encoding='utf-8').write('name,score\nada,90\n')
    import_scores(conn, 's.csv')
    other = sqlite3.connect('db.sqlite')
    assert other.execute('SELECT COUNT(*) FROM scores').fetchone() == (1,), 'commit, so another connection sees the rows'
    other.close()
    conn.close()
