import csv
import io
import json

order = {"id": 42, "items": ["tea", "scone"], "paid": True, "total": 7.5}
text = json.dumps(order, indent=2)
print(text)
back = json.loads(text)
print(back == order, type(back["total"]).__name__)

buffer = io.StringIO()                       # behaves like an open file
writer = csv.DictWriter(buffer, fieldnames=["name", "qty"], lineterminator="\n")
writer.writeheader()
writer.writerows([{"name": "tea", "qty": 2}, {"name": "scone", "qty": 1}])
print(buffer.getvalue(), end="")

for row in csv.DictReader(io.StringIO(buffer.getvalue())):
    print(row["name"], row["qty"], type(row["qty"]).__name__)