import csv
import io

# io.StringIO pretends a string is a file, handy for trying things out
data = io.StringIO("city,rain_mm\nMontreal,96\nVancouver,160\nCalgary,42\n")

reader = csv.DictReader(data)       # uses the first row as column names
rows = list(reader)
print(rows[0])

wettest = max(rows, key=lambda row: int(row["rain_mm"]))
print("Wettest:", wettest["city"])
total = sum(int(row["rain_mm"]) for row in rows)
print("Total rain:", total, "mm")
