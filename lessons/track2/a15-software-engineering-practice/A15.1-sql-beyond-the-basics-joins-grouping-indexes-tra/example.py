import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE staff (id INTEGER PRIMARY KEY, name TEXT, team TEXT);
CREATE TABLE shifts (id INTEGER PRIMARY KEY, staff_id INTEGER REFERENCES staff(id), hours INTEGER);
INSERT INTO staff VALUES (1, 'Ada', 'kitchen'), (2, 'Grace', 'floor'), (3, 'Linus', 'floor');
INSERT INTO shifts (staff_id, hours) VALUES (1, 6), (1, 8), (2, 4), (2, 4), (2, 5);
""")

print("hours per person (LEFT JOIN keeps Linus, who has no shifts):")
for row in db.execute("""
    SELECT s.name, COUNT(sh.id), COALESCE(SUM(sh.hours), 0)
    FROM staff AS s LEFT JOIN shifts AS sh ON sh.staff_id = s.id
    GROUP BY s.id ORDER BY 3 DESC"""):
    print(" ", row)

print("teams with more than 10 hours (HAVING filters groups):")
print(" ", db.execute("""
    SELECT s.team, SUM(sh.hours) FROM staff AS s JOIN shifts AS sh ON sh.staff_id = s.id
    GROUP BY s.team HAVING SUM(sh.hours) > 10 ORDER BY s.team""").fetchall())

query = "SELECT * FROM shifts WHERE staff_id = ?"
print("before index:", db.execute("EXPLAIN QUERY PLAN " + query, (2,)).fetchone()[3])
db.execute("CREATE INDEX idx_shifts_staff ON shifts(staff_id)")
print("after index: ", db.execute("EXPLAIN QUERY PLAN " + query, (2,)).fetchone()[3])
