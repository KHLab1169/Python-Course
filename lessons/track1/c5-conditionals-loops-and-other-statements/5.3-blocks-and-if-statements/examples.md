# Examples for 5.3

## Worked example: Choosing what to run

Python runs the first branch whose condition is true and skips the rest. The indented lines form the block that belongs to each branch, so the indentation must be consistent (four spaces is the convention).

## Example 1: Grading with elif in the right order

Only the first true branch runs, so 84 stops at "B" even though it is also at least 70. If the checks were in the opposite order (`score >= 70` first), every passing score would get a C. Try changing the score to 95, 70 and 52.

## Example 2: Truthy values and the conditional expression

An empty string is falsy, and `strip()` turns a string of spaces into an empty one, so it counts as "no name". The conditional expression chooses between two texts in one line. The last part shows a nested `if`; `13 <= age < 18` would say the same thing more briefly (5.4).
