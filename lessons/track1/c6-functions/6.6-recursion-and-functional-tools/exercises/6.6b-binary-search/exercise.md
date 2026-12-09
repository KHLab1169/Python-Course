# Binary search

Write a recursive binary search that returns the position of a number in a sorted list, or None.

## Hints

- Look at the middle item. If it is the target, return its position.
- If the target is smaller than the middle item, search the left half; otherwise search the right half. Pass the lower and upper positions as parameters.
- When lower is greater than upper there is nothing left to search, so return None. Give upper a default of None and set it to len(items) - 1 on the first call.

## Explanation

Each call throws away half of what is left, so even a list of a million items needs only about 20 steps. It only works on a sorted list. A common mistake is using middle instead of middle - 1 or middle + 1, which can make the search repeat forever.
