# Examples for A1.4

## Worked example: for-else, enumerate and zip

The else on a for loop runs only when the loop finished without break. zip pairs items from two lists and enumerate adds a counter.

## Example 1: enumerate, zip and strict

`enumerate` and `zip` combine neatly; the inner parentheses unpack each pair. Plain `zip` quietly stopped early, while `strict=True` raised as soon as the lengths disagreed.

## Example 2: while, break and the loop else

`while True` with `break` puts the exit test where it naturally belongs. In `first_multiple`, the `else` ran only for the second list, where the loop finished without breaking, so no "found" flag was needed.
