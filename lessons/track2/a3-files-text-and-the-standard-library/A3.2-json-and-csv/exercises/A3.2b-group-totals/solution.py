import csv
import tempfile
from collections import defaultdict
from pathlib import Path


def totals_by_region(path):
    totals = defaultdict(float)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            totals[row["region"]] += float(row["amount"])
    return dict(sorted(totals.items(), key=lambda kv: kv[1], reverse=True))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "sales.csv"
        path.write_text(
            "date,region,amount\n"
            "2026-10-01,Quebec,120.50\n"
            "2026-10-01,Ontario,80\n"
            "2026-10-02,Quebec,40\n"
            "2026-10-02,BC,300\n"
            "2026-10-03,Ontario,95.25\n",
            encoding="utf-8",
        )
        totals = totals_by_region(path)
        for region, total in totals.items():
            print(f"{region:<10}{total:>10.2f}")
        assert list(totals) == ["BC", "Ontario", "Quebec"]