import csv


def import_scores(conn, path):
    """Load the good rows of a name,score CSV file into the scores table; return how many."""
    conn.execute("CREATE TABLE IF NOT EXISTS scores (name TEXT, score INTEGER)")
    good = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name = (row.get("name") or "").strip()
            raw = (row.get("score") or "").strip()
            if not name or not raw.isdecimal() or int(raw) > 100:
                continue
            good.append((name, int(raw)))
    conn.executemany("INSERT INTO scores VALUES (?, ?)", good)
    conn.commit()
    return len(good)


def best(conn):
    """(name, score) of the highest score, or None."""
    return conn.execute("SELECT name, score FROM scores ORDER BY score DESC, name LIMIT 1").fetchone()
