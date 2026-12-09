import math
from datetime import date, timedelta

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

start = date(2026, 10, 1)
dates = [start + timedelta(days=i) for i in range(31)]
values = [round(16 - i * 0.35 + 3 * math.sin(i / 2), 1) for i in range(31)]

top = values.index(max(values))          # position of the highest value

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(dates, values, color="#2a5a8c", linewidth=2, label="Daily high")
ax.plot(dates[top], values[top], "o", color="#d1495b", markersize=8)
ax.annotate(f"Warmest: {values[top]} °C",
            xy=(dates[top], values[top]),
            xytext=(dates[top] + timedelta(days=5), values[top] - 1.5),
            arrowprops=dict(arrowstyle="->", color="#d1495b"))
ax.set_title("October daily highs")
ax.set_ylabel("Temperature (°C)")
ax.grid(alpha=0.3)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(frameon=False)
fig.autofmt_xdate()
fig.savefig("temps_polished.png", dpi=150)
print("Warmest day:", dates[top], values[top])
