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
- mypy --strict library.py reports nothing, with no Any and no # type: ignore
- The saved JSON is modelled with a TypedDict, so the save and load code is checked too
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
