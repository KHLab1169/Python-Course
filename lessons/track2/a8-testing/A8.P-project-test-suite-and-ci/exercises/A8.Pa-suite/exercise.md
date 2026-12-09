# Suite

Tests for the library project including edge cases and failures.

## Hints

- Put shared setup (a library with a few books and members, a fixed today) in conftest.py fixtures. Pass dates in explicitly so tests never depend on the real date.
- For each rule, test the line on both sides: the last loan allowed and the one refused, returned on the due date and one day late, a fine just under the cap and far over it.
- Use pytest.raises(LibraryError, match=...) for every refusal, and parametrize the fine table with readable ids.

## Explanation

The suite tests behaviour through the public methods only, so you can refactor Library's internals without rewriting tests. Boundary cases carry the most value: off-by-one errors in due dates and fines are the usual bugs in this kind of code. Checking that other members are unaffected by one member's limit catches a common mistake where the limit counts all loans.

## Checklist

- Tests for the library project including edge cases and failures
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
