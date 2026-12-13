import csv
import json
import tempfile
from pathlib import Path


def convert_value(text):
    """Return text as an int or float when it looks like one, else unchanged."""
    for kind in (float, int):
        try:
            return kind(text)
        except ValueError:
            pass
    return text


def csv_to_json(csv_path, json_path):
    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = [{key: convert_value(value) for key, value in row.items()}
                for row in csv.DictReader(f)]
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    return rows


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "books.csv"
        dst = Path(tmp) / "books.json"
        src.write_text("title,year,price\nDune,1965,12.99\nNeuromancer,1984,9.5\nUntitled,,\n", encoding="utf-8")
        rows = csv_to_json(src, dst)
        print(dst.read_text(encoding="utf-8"))
        assert rows[0] == {"title": "Dune", "year": 1965, "price": 12.99}
        assert rows[2]["year"] == ""
