from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    notes = base / "notes" / "day1.txt"          # / joins path parts
    notes.parent.mkdir(parents=True, exist_ok=True)
    notes.write_text("first line\nsecond line\n", encoding="utf-8")

    with notes.open(encoding="utf-8") as f:      # closed automatically
        for number, line in enumerate(f, start=1):
            print(number, line.rstrip("\n"))

    print(notes.name, notes.suffix, notes.stem)
    print([p.name for p in base.rglob("*.txt")])
    print("closed:", f.closed)