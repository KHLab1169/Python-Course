"""Hidden tests for exercise P7.1a, "Schema".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The table')
def test_the_table():
    import pathlib, sqlite3
    assert pathlib.Path("board.db").exists(), "Save the database in the file board.db"
    def rows(sql):
        conn = sqlite3.connect("board.db")
        try:
            return conn.execute(sql).fetchall()
        finally:
            conn.close()

    columns = [row[1] for row in rows("PRAGMA table_info(messages)")]
    missing = [c for c in ("id", "subject", "sender", "text", "reply_to", "created") if c not in columns]
    assert columns, "board.db has no table called messages"
    assert not missing, f"The table messages has no column {missing[0]}"


@case('Three sample messages')
def test_three_sample_messages():
    import pathlib, sqlite3
    assert pathlib.Path("board.db").exists(), "Save the database in the file board.db"
    def rows(sql):
        conn = sqlite3.connect("board.db")
        try:
            return conn.execute(sql).fetchall()
        finally:
            conn.close()

    got = rows("SELECT id, subject, sender, text, reply_to, created FROM messages")
    assert len(got) >= 3, f"The table has {len(got)} messages instead of three. Did you call commit()?"
    assert all(all(row[:4]) and row[5] for row in got), "Every message needs a subject, a sender, a text and a created time"
    assert any(row[4] in [other[0] for other in got] for row in got), "Make at least one sample a reply: its reply_to is the id of another message"


@case('A second run')
def test_a_second_run():
    import pathlib, sqlite3
    assert pathlib.Path("board.db").exists(), "Save the database in the file board.db"
    def rows(sql):
        conn = sqlite3.connect("board.db")
        try:
            return conn.execute(sql).fetchall()
        finally:
            conn.close()

    before = rows("SELECT COUNT(*) FROM messages")
    rerun()
    assert rows("SELECT COUNT(*) FROM messages") == before, "Running the script again added the samples again"
