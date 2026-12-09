# Examples for A7.2

## Worked example: Narrowing and exhaustive matches

Each check removes a possibility from the union, and mypy tracks that. Add a third shape to Shape without a case and mypy flags the assert_never line.

## Example 1: mypy finding three real bugs

Without running anything, mypy found that `describe` crashes when there is no tea, that a quantity was given as text, and that an int is added to a string. Strict mode added a fourth complaint: `parse_qty` has no annotations at all. Recorded with mypy 2.3.

## Example 2: Narrowing, Literal and assert_never

Each check narrows the union, so `value.upper()` is only reached when `value` is a string, and mypy knows it. With `assert_never` in the last branch, deleting the "triangle" case would make mypy report that a triangle can reach a branch meant to be impossible.
