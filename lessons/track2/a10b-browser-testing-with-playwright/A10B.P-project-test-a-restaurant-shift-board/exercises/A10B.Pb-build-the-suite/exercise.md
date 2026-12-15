# Build the suite

Write conftest.py fixtures (the server, a reset, an api context, an add_shift helper), a page object, and tests for adding shifts, validation, overlap edges and the tip split, rounding included. Then plant a bug in shiftboard.py and check that a test catches it.

## Hints

- conftest.py: the base_url server fixture, an autouse fixture that clears SHIFTS, the api context, and an add_shift() factory that asserts the seed returned 201.
- For money, use Decimal and assert the shares sum exactly to the total. Parametrize totals that cannot split evenly: 100.00 between 3, 0.01 between 3, 50.05 between 7.
- Table rows read as one string of joined cells. Check a row's cells instead: rows.nth(1).get_by_role("cell") with to_have_text([...]). Then remove the leftover-cents loop from split_tips() and run the suite.

## Explanation

Most tests run against the API, so 25 tests finish in a few seconds; the 3 browser tests prove the forms and tables work. The add_shift() helper asserts its own 201, so a broken seed fails at once instead of producing a confusing failure later. Planting bugs is how you find out whether a suite tests anything: if removing the rounding fix left every test green, the money tests would be decoration.

## Checklist

- Write conftest.py fixtures (the server, a reset, an api context, an add_shift helper), a page object, and tests for adding shifts, validation, overlap edges and the tip split, rounding included
- Tip shares add up exactly to the total, with Decimal, for totals that don't split evenly
- Overlap tests cover shifts that touch end to start, which are allowed, and shifts that overlap by a minute
- Then plant a bug in shiftboard.py and check that a test catches it
- The code is split into functions with clear names, and has no leftover debug prints
