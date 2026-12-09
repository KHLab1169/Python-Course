"""Bike-share analysis: raw data in, results and charts out.  Run: python analysis.py

make_sample_raw() writes a realistic sample so the pipeline runs offline.
With the real data, replace it with a download into raw/ (and keep raw/ out of git).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAW = Path("raw")
OUT = Path("results")
MIN_TRIP_S, MAX_TRIP_S = 60, 3 * 3600


def make_sample_raw() -> None:
    rng = np.random.default_rng(2026)
    days = pd.date_range("2026-05-01", "2026-06-30", freq="D")
    stations = [f"S{i:02d}" for i in range(1, 21)]
    downtown = stations[:6]
    temps = pd.DataFrame({"date": days, "max_temp": np.round(17 + 7 * np.sin(np.arange(len(days)) / 9)
                                                              + rng.normal(0, 3, len(days)), 1)})
    rows = []
    for day, tmax in zip(days, temps["max_temp"]):
        weekend = day.dayofweek >= 5
        hours = (rng.normal(14, 3, 300) if weekend else
                 np.concatenate([rng.normal(8, 1, 180), rng.normal(17.3, 1, 200), rng.uniform(6, 23, 120)]))
        for h in np.clip(hours, 0, 23.99):
            start = day + pd.to_timedelta(h, unit="h")
            morning = 7 <= h < 10 and not weekend
            dur = rng.lognormal(np.log(600 + 15 * tmax), 0.5)
            rows.append({
                "start_time": start,
                "end_time": start + pd.to_timedelta(dur, unit="s"),
                "start_station": rng.choice(stations[6:] if morning else stations),
                "end_station": rng.choice(downtown if morning else stations),
            })
    trips = pd.DataFrame(rows)
    junk = trips.sample(200, random_state=1).index          # undocking mistakes
    trips.loc[junk, "end_time"] = trips.loc[junk, "start_time"] + pd.Timedelta(seconds=20)
    RAW.mkdir(exist_ok=True)
    trips.to_csv(RAW / "trips.csv", index=False)
    temps.to_csv(RAW / "weather.csv", index=False)


def load_raw() -> tuple[pd.DataFrame, pd.DataFrame]:
    if not (RAW / "trips.csv").exists():
        make_sample_raw()
    trips = pd.read_csv(RAW / "trips.csv", parse_dates=["start_time", "end_time"])
    weather = pd.read_csv(RAW / "weather.csv", parse_dates=["date"])
    return trips, weather


def clean(trips: pd.DataFrame) -> pd.DataFrame:
    t = trips.assign(duration_s=(trips["end_time"] - trips["start_time"]).dt.total_seconds())
    keep = t["duration_s"].between(MIN_TRIP_S, MAX_TRIP_S)
    print(f"clean: dropped {(~keep).sum():,} of {len(t):,} trips outside {MIN_TRIP_S}s-{MAX_TRIP_S}s")
    t = t[keep].copy()
    t["date"] = t["start_time"].dt.normalize()
    t["hour"] = t["start_time"].dt.hour
    t["weekend"] = t["start_time"].dt.dayofweek >= 5
    return t


def q1_hourly(t: pd.DataFrame) -> pd.DataFrame:
    """Average trips per hour of day, weekday vs weekend."""
    per_day = t.groupby(["weekend", "date", "hour"]).size().groupby(["weekend", "hour"]).mean()
    return per_day.unstack("weekend").rename(columns={False: "weekday", True: "weekend"}).fillna(0)


def q2_weather(t: pd.DataFrame, weather: pd.DataFrame) -> tuple[pd.DataFrame, float]:
    """Median trip minutes per day joined to max temperature, and their correlation."""
    daily = t.groupby("date")["duration_s"].median().div(60).rename("median_min").reset_index()
    daily = daily.merge(weather, on="date", how="inner", validate="one_to_one")
    return daily, daily["median_min"].corr(daily["max_temp"])


def q3_flows(t: pd.DataFrame) -> pd.Series:
    """Weekday 7-10am departures minus arrivals per station (positive = source)."""
    rush = t[(~t["weekend"]) & t["hour"].between(7, 9)]
    net = rush["start_station"].value_counts().sub(rush["end_station"].value_counts(), fill_value=0)
    return net.sort_values().astype(int)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    trips, weather = load_raw()
    t = clean(trips)

    hourly = q1_hourly(t)
    hourly.to_csv(OUT / "q1_hourly.csv")
    ax = hourly.plot(figsize=(8, 4), color=["#9AA5B1", "#2A5A8C"])
    peak = hourly["weekday"].idxmax()
    ax.set_title(f"Weekday trips peak at {peak}:00; weekends peak at {hourly['weekend'].idxmax()}:00")
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("Trips per day")
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "q1_hourly.png", dpi=120)
    plt.close(ax.figure)

    daily, r = q2_weather(t, weather)
    daily.to_csv(OUT / "q2_weather.csv", index=False)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(daily["max_temp"], daily["median_min"], color="#2A5A8C")
    ax.set_title(f"Warmer days, longer trips (r = {r:.2f})")
    ax.set_xlabel("Daily max temperature (°C)")
    ax.set_ylabel("Median trip (min)")
    fig.tight_layout()
    fig.savefig(OUT / "q2_weather.png", dpi=120)
    plt.close(fig)

    net = q3_flows(t)
    net.to_csv(OUT / "q3_net_flow.csv", header=["net_departures"])
    print(f"Q1 weekday peak hour: {peak}:00")
    print(f"Q2 correlation, max temp vs median trip length: {r:.2f}")
    print(f"Q3 biggest morning sink: {net.index[0]} ({net.iloc[0]}), "
          f"biggest source: {net.index[-1]} (+{net.iloc[-1]})")
    print("wrote", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
    # reproducibility check: a second run produces identical CSVs
    first = {p.name: p.read_bytes() for p in OUT.glob("*.csv")}
    main()
    assert first == {p.name: p.read_bytes() for p in OUT.glob("*.csv")}
    print("rerun produced identical results")
