import sqlite3, time

def health(db_path, started_at, now):
    checks = {}
    try:
        conn = sqlite3.connect(db_path)
        conn.execute("SELECT 1").fetchone()
        conn.close()
        checks["database"] = "ok"
    except sqlite3.Error as e:
        checks["database"] = f"failed: {e}"
    checks["uptime_s"] = int(now - started_at)
    status = 200 if checks["database"] == "ok" else 503
    return status, checks

start = time.time()
print(health(":memory:", start, start + 42))
print(health("/no/such/folder/app.db", start, start + 43))