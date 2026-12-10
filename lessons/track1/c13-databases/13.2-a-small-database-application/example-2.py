import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE foods (name TEXT, kcal INTEGER, kind TEXT)")
conn.executemany("INSERT INTO foods VALUES (?, ?, ?)",
                 [("apple", 52, "fruit"), ("banana", 89, "fruit"), ("bread", 265, "grain"),
                  ("rice", 130, "grain"), ("cheddar", 403, "dairy")])

def under(limit):
    return [n for (n,) in conn.execute("SELECT name FROM foods WHERE kcal < ? ORDER BY kcal", (limit,))]

def by_kind():
    return conn.execute("SELECT kind, COUNT(*), ROUND(AVG(kcal)) FROM foods GROUP BY kind ORDER BY kind").fetchall()

menu = {"1": ("Foods under 100 kcal", lambda: under(100)), "2": ("Average per kind", by_kind)}
for choice in ["1", "2", "9"]:
    label, action = menu.get(choice, ("Unknown choice", lambda: "try 1 or 2"))
    print(f"{choice}. {label}: {action()}")