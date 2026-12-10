import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE messages (id INTEGER PRIMARY KEY, subject TEXT, reply_to INTEGER)")
db.executemany("INSERT INTO messages (subject) VALUES (?)", [(f"Thread {n}",) for n in range(1, 48)])

def validate(form):
    errors = []
    if not form.get("subject", "").strip():
        errors.append("Please give your message a subject.")
    if len(form.get("text", "")) > 2000:
        errors.append("Messages are limited to 2000 characters.")
    parent = form.get("reply_to")
    if parent and not db.execute("SELECT 1 FROM messages WHERE id = ?", (parent,)).fetchone():
        errors.append(f"There is no message {parent} to reply to.")
    return errors

def page_of_threads(page, per_page=20):
    rows = db.execute("SELECT id, subject FROM messages WHERE reply_to IS NULL ORDER BY id DESC LIMIT ? OFFSET ?",
                      (per_page, (page - 1) * per_page)).fetchall()
    return [subject for _, subject in rows]

print(validate({"subject": " ", "text": "x" * 3000, "reply_to": "99"}))
print(validate({"subject": "Hello", "text": "hi", "reply_to": "5"}))
third = page_of_threads(3)
print(len(third), "threads on page 3:", third)