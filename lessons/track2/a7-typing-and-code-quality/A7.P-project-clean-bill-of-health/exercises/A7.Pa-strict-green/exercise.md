# Strict green

The library project passes mypy --strict.

## Hints

- Run mypy --strict library.py and group the errors: missing annotations, Optional handling and Any from JSON.
- Model the saved JSON with a TypedDict so the save code is checked too.
- Every Optional must be narrowed before use, for example `if loan.returned` before calling .isoformat().

## Explanation

Frozen dataclasses for books and members, a mutable Loan, and a TypedDict for the saved form give mypy a full picture of the data. Rules live in one place, Library.checkout, and raise a specific LoanError. The load method reads json.loads output, which is Any; strict mode allows it, but validating the shape would make it safer still.

## Checklist

- The library project passes mypy --strict
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
