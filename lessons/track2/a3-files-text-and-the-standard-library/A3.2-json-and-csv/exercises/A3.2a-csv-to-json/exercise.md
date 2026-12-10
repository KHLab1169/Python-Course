# CSV to JSON

Convert a CSV with headers to a JSON list of objects, turning numeric columns into numbers.

## Hints

- csv.DictReader turns each row into a dict keyed by the header, which is exactly the JSON object you want.
- Write a small helper that tries int(), then float(), and falls back to the original string when both raise ValueError.
- Build the list with a comprehension over the reader, then json.dump(rows, f, indent=2).

## Explanation

DictReader does the header work, and convert_value turns numeric text into numbers by trying the strictest type first. Trying int before float matters: float('1965') would succeed and give 1965.0. Empty cells stay as empty strings here; decide deliberately whether they should become None instead.
