import csv
import io

row = {"name": "Lima, Ana", "email": "ana@example.com"}

joined = "name,email\n" + ",".join(row.values()) + "\n"
print("joined: ", next(csv.DictReader(io.StringIO(joined))))

out = io.StringIO()
writer = csv.DictWriter(out, fieldnames=["name", "email"])
writer.writeheader()
writer.writerow(row)
print("written:", next(csv.DictReader(io.StringIO(out.getvalue()))))
print(out.getvalue().splitlines()[1])
