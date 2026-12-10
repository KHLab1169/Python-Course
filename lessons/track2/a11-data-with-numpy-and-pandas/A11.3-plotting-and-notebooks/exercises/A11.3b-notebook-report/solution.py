# %% [markdown]
# # Do weekend orders differ from weekday orders?
#
# **Question.** The team wants to know whether to staff support differently on weekends.
# We compare order volume and order size by day of week for January to June 2026.
#
# **Data.** One row per order: date, items, total. (Generated here so the notebook runs anywhere;
# swap `load_orders()` for `pd.read_csv("data/orders.csv")` with real data.)
#
# Open as a notebook: `jupytext --to notebook report.py`, or open it in VS Code. It also runs as a script.

# %%
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def load_orders() -> pd.DataFrame:
    rng = np.random.default_rng(11)
    days = pd.date_range("2026-01-01", "2026-06-30", freq="D")
    rows = []
    for day in days:
        weekend = day.dayofweek >= 5
        for _ in range(rng.poisson(28 if weekend else 45)):
            items = rng.integers(1, 9 if weekend else 5)
            rows.append({"date": day, "items": items, "total": round(items * rng.uniform(9, 16), 2)})
    return pd.DataFrame(rows)


orders = load_orders()
orders.head()

# %% [markdown]
# ## Check the data
# No missing values, positive totals, dates within the period.

# %%
assert orders.notna().all().all()
assert (orders["total"] > 0).all()
print(f"{len(orders):,} orders from {orders['date'].min():%b %d} to {orders['date'].max():%b %d}")

# %% [markdown]
# ## Orders per day and order size, by day of week

# %%
orders["weekday"] = orders["date"].dt.day_name()
orders["is_weekend"] = orders["date"].dt.dayofweek >= 5
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

per_day = orders.groupby(["date", "weekday"]).size().groupby("weekday").mean().reindex(order)
avg_total = orders.groupby("weekday")["total"].mean().reindex(order)
summary = pd.DataFrame({"orders_per_day": per_day.round(1), "avg_order_$": avg_total.round(2)})
print(summary.to_string())

# %%
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
colors = ["#9AA5B1"] * 5 + ["#2A5A8C"] * 2
axes[0].bar(range(7), per_day.values, color=colors)
axes[0].set_title("Fewer orders on weekends")
axes[1].bar(range(7), avg_total.values, color=colors)
axes[1].set_title("...but weekend orders are bigger")
for ax in axes:
    ax.set_xticks(range(7), [d[:3] for d in order])
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Orders per day")
axes[1].set_ylabel("Average order ($)")
fig.tight_layout()
fig.savefig("weekday_vs_weekend.png", dpi=120)

# %% [markdown]
# ## Conclusion

# %%
wk = orders.groupby("is_weekend").agg(orders=("total", "size"), avg_total=("total", "mean"))
days_count = orders.groupby("is_weekend")["date"].nunique()
vol_drop = 1 - (wk.loc[True, "orders"] / days_count[True]) / (wk.loc[False, "orders"] / days_count[False])
size_gain = wk.loc[True, "avg_total"] / wk.loc[False, "avg_total"] - 1
print(f"Weekend days have {vol_drop:.0%} fewer orders, but each order is {size_gain:.0%} larger.")
print(f"Recommendation: staff weekends for about {1 - vol_drop:.0%} of weekday volume, "
      "with people who can handle larger, multi-item orders.")
