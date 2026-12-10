from datetime import datetime

raw = ["2026-10-01", "2026-10-15", "2026-11-02"]
dates = [datetime.strptime(text, "%Y-%m-%d") for text in raw]

for d in dates:
    print(d.strftime("%a %d %b"), "is day", d.timetuple().tm_yday, "of the year")

gap = dates[2] - dates[0]
print("Days between first and last:", gap.days)
