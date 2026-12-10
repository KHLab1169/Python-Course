import os
from pathlib import Path

base = Path("project")
(base / "data").mkdir(parents=True, exist_ok=True)
for name in ["jan.csv", "feb.csv", "notes.txt"]:
    (base / "data" / name).write_text("x\n")

csv_files = sorted(p.name for p in (base / "data").glob("*.csv"))
print("CSV files:", csv_files)

report = base / "data" / "feb.csv"
print(report.suffix, report.stem, report.parent.name, report.exists())
print(os.path.join("project", "data", "jan.csv") == str(base / "data" / "jan.csv"))
print("HOME set:", "HOME" in os.environ or "USERPROFILE" in os.environ)
print("LANGUAGE:", os.environ.get("MY_APP_LANGUAGE", "en (default)"))