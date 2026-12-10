import csv
import math
from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def read_series(path):
    dates, values = [], []
    with open(path, newline="") as f:
        for row in csv.reader(f):
            if not row or row[0].startswith("#"):
                continue
            dates.append(datetime.strptime(row[0], "%Y-%m-%d"))
            values.append(float(row[1]))
    return dates, values


def plot(path, out_name):
    dates, values = read_series(path)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(dates, values, label="Daily high")
    ax.set_title("Daily high temperature, October")
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature (°C)")
    ax.legend()
    fig.autofmt_xdate()                      # tilt the date labels
    fig.savefig(out_name + ".png", dpi=120)
    fig.savefig(out_name + ".pdf")
    plt.close(fig)                           # free the memory
    print(f"Saved {out_name}.png and {out_name}.pdf from {len(values)} rows")


if __name__ == "__main__":
    # Sample data: a cooling month with a little wobble
    with open("temps.csv", "w") as f:
        f.write("# date,high_c\n")
        for day in range(1, 32):
            high = 16 - day * 0.35 + 3 * math.sin(day / 2)
            f.write(f"2026-10-{day:02d},{high:.1f}\n")
    plot("temps.csv", "temps")
