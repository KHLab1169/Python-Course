# Examples for A10B.P

## Worked example: The app under test: shift board

Read the app before you plan: problem() holds the shift rules, split_tips() the money. Tips are split by hours worked, in cents, and the leftover cents go to whoever was rounded down most, so the shares always add up to the total. DELETE /api/shifts exists only so tests can reset the board.

## Example 1: The rules that need the sharpest tests

The overlap rule uses strict comparisons, so back-to-back shifts are allowed while a single minute of overlap is caught: exactly the boundaries a test table should pin down. The tip split works in whole cents and hands out leftover cents by hours worked, so even 0.01 among three people sums exactly.

## Example 2: A property test that guards the money rule

Instead of a handful of hand-picked amounts, Hypothesis generated 300 combinations of totals and staff hours, including one person, a zero total and twelve people with awkward hours. The money invariant held for all of them; in the project this test sits beside the API and browser tests as the strongest guarantee.
