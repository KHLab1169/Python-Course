import matplotlib
matplotlib.use("Agg")
import pandas as pd

df = pd.DataFrame({
    "week": pd.date_range("2026-09-07", periods=8, freq="W-MON"),
    "tea": [40, 42, 47, 51, 55, 60, 58, 66],
    "coffee": [70, 68, 69, 66, 64, 63, 61, 60],
}).set_index("week")

ax = df.plot(figsize=(7, 3.5), marker="o", title="Tea is catching up with coffee")
ax.set_ylabel("Cups sold per week")
ax.set_xlabel("")
ax.figure.savefig("tea_vs_coffee.png", dpi=120, bbox_inches="tight")
print("lines drawn:", [line.get_label() for line in ax.get_lines()])
print("growth over 8 weeks:", (df.iloc[-1] / df.iloc[0] - 1).round(2).to_dict())