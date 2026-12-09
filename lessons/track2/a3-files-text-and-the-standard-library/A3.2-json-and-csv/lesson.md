# JSON and CSV

json.load/dump, csv.DictReader/DictWriter, type conversion and malformed data.

## Idea

**JSON** and **CSV** are the two formats you will meet most. JSON represents nested data (objects, arrays, strings, numbers, booleans, null), mapping naturally to Python dicts, lists, str, int/float, bool and None. `json.dumps`/`loads` convert to and from strings; `json.dump`/`load` work with files. JSON has no dates, sets, tuples or Decimals, so you decide how to convert them (often to ISO strings or lists), for example with a `default=` function.

**CSV** is flat: rows of fields, usually with a header line. The `csv` module handles the tricky parts (fields containing commas, quotes and newlines) that a naive `line.split(",")` gets wrong. `csv.DictReader` yields each row as a dict keyed by the header; `DictWriter` writes dicts. Open CSV files with `newline=""` so the module controls line endings.

Every CSV field is a **string**. Converting types is your job, and real-world files are messy: missing values, stray spaces, "N/A", thousands separators. Robust code converts each row inside a `try`, collects the bad rows with their line numbers, and carries on, instead of crashing on row 9,812 of 10,000.

## How

- `json.dumps(obj, indent=2, sort_keys=True)`, `json.loads(text)`; `json.dump(obj, f)`, `json.load(f)`.
- Custom types: `json.dumps(obj, default=str)` or a function converting dates and Decimals.
- `csv.DictReader(f)`, `csv.DictWriter(f, fieldnames=[...])` with `writeheader()` and `writerows()`.
- Open with `newline=""` and `encoding="utf-8"`.
- Convert types per row; catch ValueError and record `reader.line_num`.
- `json.JSONDecodeError` reports the line and column of broken JSON.

## Common mistakes

**Splitting CSV lines on commas.** Quoted fields break it. Use the `csv` module.

**Forgetting that CSV values are strings.** `"3" + "2"` is `"32"`. Convert types.

**Letting one bad row stop the whole import.** Catch, record the line number, continue.

## Key points

- JSON for nested data, CSV for flat tables.
- Convert unsupported types with `default=` when writing JSON.
- `DictReader`/`DictWriter` handle quoting; open with `newline=""`.
- Convert and validate each row; report bad rows with line numbers.
