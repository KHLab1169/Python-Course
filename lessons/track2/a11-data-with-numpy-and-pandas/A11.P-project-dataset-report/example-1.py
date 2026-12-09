import json
from pathlib import Path

import pandas as pd

RAW, OUT = Path("raw"), Path("results")
RAW.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)
(RAW / "rides.csv").write_text("""date,station,riders
2026-10-05,Berri,1200
2026-10-05,Atwater,640
2026-10-06,Berri,
2026-10-06,Atwater,700
2026-10-12,Berri,1350
2026-10-12,Atwater,-5
2026-10-13,Berri,1290
2026-10-13,Atwater,710
""")

def get_raw():
    return pd.read_csv(RAW / "rides.csv", parse_dates=["date"])

def clean(df, log):
    before = len(df)
    df = df.dropna(subset=["riders"])
    log.append(f"dropped {before - len(df)} rows with missing riders")
    bad = df["riders"] < 0
    log.append(f"dropped {int(bad.sum())} rows with negative riders")
    return df[~bad].assign(week=lambda d: d["date"].dt.isocalendar().week)

def busiest_station(df):
    return df.groupby("station")["riders"].mean().round(1).sort_values(ascending=False)

def weekly_change(df):
    weekly = df.groupby("week")["riders"].sum()
    return round(float(weekly.iloc[-1] / weekly.iloc[0] - 1), 3)

def run():
    log = []
    df = clean(get_raw(), log)
    results = {"busiest": busiest_station(df).to_dict(), "weekly_change": weekly_change(df), "cleaning": log}
    (OUT / "summary.json").write_text(json.dumps(results, indent=2))
    return results

first, second = run(), run()
print(json.dumps(first, indent=1))
print("rerun gives identical results:", first == second)