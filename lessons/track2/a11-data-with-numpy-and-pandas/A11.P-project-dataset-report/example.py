from pathlib import Path

import pandas as pd

RAW, OUT = Path("raw"), Path("results")


def get_raw() -> pd.DataFrame:  # step 1: never edit raw files by hand
    RAW.mkdir(exist_ok=True)
    path = RAW / "temps.csv"
    if not path.exists():  # stand-in for a download
        path.write_text("city,month,temp\nMTL,1,-9.7\nMTL,7,21.2\nTOR,1,-5.5\nTOR,7,22.3\n")
    return pd.read_csv(path)


def analyse(df: pd.DataFrame) -> pd.DataFrame:  # step 2: pure function, easy to test
    wide = df.pivot(index="city", columns="month", values="temp")
    return wide.assign(range=wide[7] - wide[1])


OUT.mkdir(exist_ok=True)
result = analyse(get_raw())
result.to_csv(OUT / "seasonal_range.csv")  # step 3: outputs are regenerated, never edited
print(result)
