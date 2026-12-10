# Examples for A2.2

## Worked example: Keys, itemgetter and stability

sorted() returns a new list while list.sort() changes the list and returns None. Python's sort is stable, so items with equal keys stay in their original order.

## Example 1: Keys, tuples and itemgetter

The tuple key sorts by author, and within each author newest first thanks to the negated year. Plain sorting puts capital letters first; `str.casefold` ignores case. `sort()` changed `words` in place and returned None.

## Example 2: Stable multi-pass sorting and top-N

Ada and Ben earn the same, so after the stable second pass they keep the order from the first pass (names Z to A: Ben before Ada). This works even though names cannot be negated. `nlargest` finds the top two without sorting the whole list, and `itemgetter(1, 2)` builds a tuple key from two positions.
