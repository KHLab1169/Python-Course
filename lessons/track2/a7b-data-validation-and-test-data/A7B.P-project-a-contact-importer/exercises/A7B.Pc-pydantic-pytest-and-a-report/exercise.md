# Pydantic, pytest and a report

Finish the importer as a small project on your computer.

- Replace the hand-written row checks with a Pydantic model, ContactRow, using field validators for the normalization (strip, lower-case, phone digits). Keep import_contacts's messages in the same "row N: field: problem" form by turning each entry of ValidationError.errors() into one message.
- A pytest suite in tests/test_import.py that uses make_row and to_csv for every case: valid rows, each kind of bad value, duplicates, a missing column, a name with a comma.
- One property-based test with Hypothesis: for any list of rows built from valid generated names, emails and phones, importing to_csv(rows) gives back the same names and normalized emails.
- A command, python -m contacts import FILE.csv, that prints how many contacts were imported and then each error on its own line, and exits with status 1 if there were errors.

## Hints

- In a field validator with mode="before", you see the raw string and can normalize it before the type and constraint checks run.
- error.errors() gives dicts with "loc" (a tuple, such as ("email",)) and "msg"; join them into f"row {n}: {loc[0]}: {msg}".
- Hypothesis: st.lists(st.builds(make_row, name=st.text(min_size=1).filter(str.strip)), max_size=20) gives rows with awkward names.

## Explanation

Moving the rules into a Pydantic model keeps the importer's behaviour while making the rules declarative, and it is the same model a FastAPI upload endpoint would use. The factories pay off in the pytest suite, where each case is a single readable line, and the property-based test checks the whole round trip, quoting included, with inputs nobody would think to write by hand.

## Checklist

- ContactRow validates and normalizes rows, and the import messages keep the "row N: field: problem" form
- Every pytest case builds its CSV with make_row and to_csv
- The Hypothesis round-trip test passes, including names with commas, quotes and non-ASCII letters
- python -m contacts import FILE.csv reports the count and every error, and exits with status 1 when there were errors
