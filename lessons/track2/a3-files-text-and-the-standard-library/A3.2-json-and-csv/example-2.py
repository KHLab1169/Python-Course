import csv
import io

raw = '''name,qty,price
"Tea, green",3,2.50
Scones,two,3.00
Cake,1,
"Coffee ""Strong""",2,4.25
'''
good, bad = [], []
reader = csv.DictReader(io.StringIO(raw, newline=""))
for row in reader:
    try:
        good.append({"name": row["name"], "qty": int(row["qty"]), "price": float(row["price"])})
    except ValueError as error:
        bad.append((reader.line_num, row["name"], str(error)))

for item in good:
    print(item)
for line, name, why in bad:
    print(f"line {line} ({name}): {why}")

out = io.StringIO()
writer = csv.DictWriter(out, fieldnames=["name", "total"])
writer.writeheader()
writer.writerows({"name": g["name"], "total": g["qty"] * g["price"]} for g in good)
print(out.getvalue())