# Project: a contact importer

Build the import step of a contacts app: parse an uploaded CSV into validated contacts, keep the good rows, report every bad one by row and field, then write the factories that make its tests easy.

## Idea

Importing a spreadsheet is the classic boundary. The file comes from a person, exported from some other tool, and it will contain surprises: spaces around values, emails in capitals, phone numbers written five different ways, a row with a missing name, the same person twice. A good importer neither crashes on the first bad row nor silently drops rows; it imports everything valid and returns a clear report of the rest, by row number and field, so the person can fix the file and import again.

The structure follows the module. A frozen `Contact` dataclass is the valid type. A row parser **normalizes** (strip, lower-case the email, keep only the digits of a phone number) and **validates**, collecting every problem in the row. The importer checks the header once (a missing column is a problem with the whole file, so it raises), then processes rows, using the spreadsheet's row numbers (the header is row 1) so messages match what the person sees. Duplicates are a cross-row rule: the second occurrence of an email is reported, pointing at the first.

Then the tests. Writing CSV text by hand for every case is tedious and error-prone: quoting a name with a comma in it, keeping the header in step. A **row factory** gives a valid row with unique values and accepts overrides; a small `to_csv` helper turns rows into a file with the right header and quoting. Each test then reads like its intent: "two rows with the same email" or "a row whose phone has letters".

## How

- `csv.DictReader(io.StringIO(text))`; its `fieldnames` is the header. `enumerate(reader, start=2)` gives spreadsheet row numbers.
- Normalize first, then validate the normalized values. `"".join(ch for ch in phone if ch.isdigit())`.
- Collect `f"row {n}: field: problem"` messages; keep good rows; return both.
- Duplicates: a dict from email to the first row number that used it.
- Factory: `itertools.count`, defaults, overrides, unknown names refused. `csv.DictWriter` with `io.StringIO` writes correctly quoted CSV.

## Common mistakes

**Stopping at the first bad row.** The person fixes one row per attempt.

**Row numbers that don't match the spreadsheet.** Count the header as row 1, so the first data row is row 2.

**Validating before normalizing.** `" Ana@Example.com "` is a fine email once stripped and lower-cased.

**Building CSV with string joins.** A name like "Lima, Ana" breaks the columns; let the csv module quote it.

## Key points

- Import the valid rows, report every invalid one by row and field.
- Normalize, then validate; check the header once.
- Cross-row rules such as duplicates point back to the first occurrence.
- Factories and a to_csv helper make importer tests short and exact.
