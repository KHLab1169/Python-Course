import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from datetime import date, timedelta
from pathlib import Path

days = [date(2026, 11, 1) + timedelta(days=i) for i in range(10)]
steps = [6200, 8450, 4100, 9900, 7300, 12000, 3000, 8100, 7600, 9400]

def moving_average(values, n=3):
    return [sum(values[max(0, i - n + 1):i + 1]) / len(values[max(0, i - n + 1):i + 1]) for i in range(len(values))]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(days, steps, marker="o", label="steps")
ax.plot(days, moving_average(steps), linestyle="--", label="3-day average")
ax.set_title("Daily steps, November 2026")
ax.set_xlabel("Date")
ax.set_ylabel("Steps per day")
ax.legend()
fig.autofmt_xdate()
fig.savefig("steps.png", dpi=150)
fig.savefig("steps.pdf")
print(sorted(p.suffix for p in Path(".").glob("steps.*")))
print([round(v) for v in moving_average(steps)][:5])