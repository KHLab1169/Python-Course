import sqlite3
from fastapi import Depends, FastAPI
from fastapi.responses import HTMLResponse
from fastapi.testclient import TestClient

def format_shift(row):                                       # unit level
    return f"{row['employee']} {row['day']} {row['start']}-{row['end']}"

def get_db():
    con = sqlite3.connect(":memory:", check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.execute("CREATE TABLE shifts (employee TEXT, day TEXT, start TEXT, end TEXT)")
    con.execute("INSERT INTO shifts VALUES ('Ana', 'Fri', '09:00', '17:00')")
    return con

app = FastAPI()

@app.get("/api/shifts")                                      # API level
def list_shifts(db=Depends(get_db)):
    return [dict(r) for r in db.execute("SELECT * FROM shifts")]

@app.get("/", response_class=HTMLResponse)                   # page level
def board(db=Depends(get_db)):
    items = "".join(f"<li>{format_shift(r)}</li>" for r in db.execute("SELECT * FROM shifts"))
    return f"<h1>Shift board</h1><ul>{items}</ul>"

assert format_shift({"employee": "Ana", "day": "Fri", "start": "09:00", "end": "17:00"}) == "Ana Fri 09:00-17:00"
client = TestClient(app)
assert client.get("/api/shifts").json() == [{"employee": "Ana", "day": "Fri", "start": "09:00", "end": "17:00"}]
page = client.get("/").text
assert "<li>Ana Fri 09:00-17:00</li>" in page
print("unit, API and page checks pass:", page)