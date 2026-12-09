# Stats function

stats(numbers) returns (minimum, maximum, mean, median) as a tuple and raises ValueError on an empty list.

## Hints

- Raise ValueError first if the list is empty: raise ValueError("...").
- Sort a copy with sorted(); the minimum and maximum are then the first and last items.
- The median is the middle item for an odd count and the average of the two middle items for an even count. Return all four values separated by commas.

## Explanation

sorted() returns a new list, so the caller's data is never reordered behind their back. Raising early on empty input gives a clear message instead of a ZeroDivisionError from the mean. The tuple return lets callers unpack all four values in one line.
