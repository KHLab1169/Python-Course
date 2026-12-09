# Examples for 6.6

## Worked example: Functions that call themselves

Every recursive function needs a base case that stops the calls, and each call must move closer to it. map applies a function to every item; filter keeps the items for which a function returns true; lambda writes a small function in one expression.

## Example 1: Recursion with a clear base case

`total_size` handles folders nested to any depth, which would be awkward with plain loops. Binary search halves the range on each call; when `low` passes `high`, the item is not there.

## Example 2: map, filter and lambda next to comprehensions

Each pair gives the same result; the comprehension usually reads more naturally. `lambda` is most useful as a quick `key=`. The last function has no base case, so it recurses until Python raises a RecursionError.
