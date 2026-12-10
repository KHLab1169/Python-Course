"""Five charts, each titled with its finding.  Run: python charts.py  (writes chart1..5.png)"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BLUE, GREY = "#2A5A8C", "#9AA5B1"
rng = np.random.default_rng(3)

orders = pd.DataFrame({
    "date": pd.date_range("2026-01-01", periods=180, freq="D"),
    "revenue": np.linspace(800, 1400, 180) + rng.normal(0, 120, 180),
})
regions = pd.Series({"QC": 48200, "ON": 61500, "BC": 22900, "AB": 17400, "NS": 6100})
delivery_days = rng.gamma(shape=2.2, scale=1.4, size=500)
ads = pd.DataFrame({"spend": rng.uniform(100, 2000, 60)})
ads["signups"] = (ads["spend"] * 0.12 + rng.normal(0, 25, 60)).round()
tickets = pd.DataFrame({
    "team": np.repeat(["Email", "Chat", "Phone"], 120),
    "minutes": np.concatenate([rng.gamma(3, 12, 120), rng.gamma(2, 4, 120), rng.gamma(4, 3, 120)]),
})


def finish(fig, ax, name):
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(name, dpi=120)
    plt.close(fig)
    print("saved", name, "-", ax.get_title())


# 1. Trend: line chart of weekly revenue
weekly = orders.set_index("date")["revenue"].resample("W").sum()
change = weekly.iloc[-4:].mean() / weekly.iloc[:4].mean() - 1
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(weekly.index, weekly.values, color=BLUE)
ax.set_title(f"Weekly revenue is up {change:.0%} since January")
ax.set_ylabel("Revenue ($)")
ax.set_ylim(0, None)
finish(fig, ax, "chart1.png")

# 2. Comparison: sorted horizontal bars, leader highlighted
r = regions.sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(r.index, r.values, color=[BLUE if v == r.max() else GREY for v in r.values])
ax.set_title(f"{r.idxmax()} leads with {r.max() / r.sum():.0%} of sales")
ax.set_xlabel("Sales ($)")
finish(fig, ax, "chart2.png")

# 3. Distribution: histogram with the median marked
med = np.median(delivery_days)
late = (delivery_days > 7).mean()
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(delivery_days, bins=30, color=BLUE)
ax.axvline(med, color="black", linestyle="--")
ax.set_title(f"Median delivery is {med:.1f} days; {late:.0%} take over a week")
ax.set_xlabel("Days to deliver")
ax.set_ylabel("Orders")
finish(fig, ax, "chart3.png")

# 4. Relationship: scatter with a fitted line
slope, intercept = np.polyfit(ads["spend"], ads["signups"], 1)
corr = ads["spend"].corr(ads["signups"])
xs = np.array([ads["spend"].min(), ads["spend"].max()])
fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(ads["spend"], ads["signups"], color=BLUE, alpha=0.7)
ax.plot(xs, slope * xs + intercept, color="black")
ax.set_title(f"Each $100 of ads brings about {slope * 100:.0f} sign-ups (r = {corr:.2f})")
ax.set_xlabel("Ad spend ($)")
ax.set_ylabel("Sign-ups")
finish(fig, ax, "chart4.png")

# 5. Spread across groups: box plot
medians = tickets.groupby("team")["minutes"].median().sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
ax.boxplot([tickets.loc[tickets["team"] == t, "minutes"] for t in medians.index],
           tick_labels=list(medians.index), orientation="horizontal")
ax.set_title(f"{medians.index[0]} resolves tickets fastest ({medians.iloc[0]:.0f} min median)")
ax.set_xlabel("Minutes to resolve")
finish(fig, ax, "chart5.png")
