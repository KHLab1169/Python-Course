import math
from datetime import date, timedelta

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def moving_average(values, n):
    """Average of each run of n values. The result is n-1 items shorter."""
    return [sum(values[i - n + 1:i + 1]) / n for i in range(n - 1, len(values) - 1)]


if __name__ == "__main__":
    start = date(2026, 10, 1)
    dates = [start + timedelta(days=i) for i in range(31)]
    values = [16 - i * 0.35 + 3 * math.sin(i / 2) for i in range(31)]

    avg = moving_average(values, 7)
    assert len(avg) == len(values) - 6
    assert moving_average([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(dates, values, label="Daily high", alpha=0.5)
    ax.plot(dates[6:], avg, label="7-day average", linewidth=2.5)
    ax.set_title("Daily high and its 7-day average")
    ax.set_ylabel("Temperature (°C)")
    ax.legend()
    fig.autofmt_xdate()
    fig.savefig("temps_avg.png", dpi=120)
    print("Saved temps_avg.png;", f"last average {avg[-1]:.1f} °C")
