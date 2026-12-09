import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

rng = np.random.default_rng(7)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [120, 135, 128, 190, 240, 260]
by_store = {"Montréal": 420, "Toronto": 365, "Québec": 210, "Ottawa": 180}
order_values = rng.gamma(3, 6, 500)

fig, axes = plt.subplots(1, 3, figsize=(13, 3.5))
axes[0].plot(months, sales, marker="o")
axes[0].set_title("Sales doubled after the April price cut")
axes[0].set_ylabel("Orders per month")
axes[0].annotate("price cut", xy=(3, 190), xytext=(0.3, 230), arrowprops={"arrowstyle": "->"})

names, values = zip(*sorted(by_store.items(), key=lambda kv: kv[1]))
axes[1].barh(names, values)
axes[1].set_title("Montréal sells the most")
axes[1].set_xlabel("Orders (Q2)")

axes[2].hist(order_values, bins=25)
axes[2].axvline(np.median(order_values), linestyle="--")
axes[2].set_title(f"Typical order: about ${np.median(order_values):.0f}")
axes[2].set_xlabel("Order value ($)")
for ax in axes:
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("three_questions.png", dpi=120, bbox_inches="tight")
print("saved:", Path("three_questions.png").stat().st_size > 10_000, "| charts:", [ax.get_title() for ax in axes])