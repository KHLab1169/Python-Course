import re
from datetime import date

raw = [
    {"number": 101, "created": date(2026, 1, 5), "title": "Crash on save", "body": "### Steps\n1. Open file\n2. Save\n\n<!-- template -->\n**Expected** no crash", "labels": ["editor"]},
    {"number": 140, "created": date(2026, 3, 2), "title": "Save crashes app", "body": "Duplicate of #101", "labels": ["editor", "duplicate"]},
    {"number": 180, "created": date(2026, 6, 9), "title": "Login loop", "body": "Keeps redirecting to /login", "labels": ["auth"]},
    {"number": 220, "created": date(2026, 9, 1), "title": "Cannot sign in, endless redirect", "body": "dup of #180", "labels": ["auth", "duplicate"]},
]

def clean(issue):
    dup = re.search(r"(?i)\bdup(?:licate)?\s+of\s+#(\d+)", issue["body"])
    body = re.sub(r"<!--.*?-->", "", issue["body"], flags=re.S)
    body = re.sub(r"[#*`>]+", "", body)
    return {"id": issue["number"], "created": issue["created"], "text": f"{issue['title']}. {' '.join(body.split())}",
            "component": next(l for l in issue["labels"] if l != "duplicate"), "duplicate_of": int(dup[1]) if dup else None}

rows = [clean(i) for i in raw]
cutoff = date(2026, 6, 1)
train = [r for r in rows if r["created"] < cutoff]
test = [r for r in rows if r["created"] >= cutoff]
for r in rows:
    print(r["id"], r["component"], r["duplicate_of"], "|", r["text"][:50])
print("train:", [r["id"] for r in train], "| test:", [r["id"] for r in test])