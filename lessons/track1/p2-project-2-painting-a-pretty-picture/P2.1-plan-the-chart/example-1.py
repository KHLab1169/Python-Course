import csv
from pathlib import Path

Path("steps.csv").write_text("""day,steps
Mon,6200
Tue,8450
Wed,4100
Thu,9900
Fri,7300
""")

def read_steps(path):
    days, steps = [], []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            days.append(row["day"])
            steps.append(int(row["steps"]))
    return days, steps

days, steps = read_steps("steps.csv")
print(days)
print(steps, "average", sum(steps) // len(steps))