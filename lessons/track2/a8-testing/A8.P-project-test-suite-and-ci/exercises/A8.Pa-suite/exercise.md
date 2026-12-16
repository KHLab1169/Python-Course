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
- Each rule is tested on both sides of its limit
- Dates are passed in, so no test depends on today's date
- The code is split into functions with clear names, and has no leftover debug prints
