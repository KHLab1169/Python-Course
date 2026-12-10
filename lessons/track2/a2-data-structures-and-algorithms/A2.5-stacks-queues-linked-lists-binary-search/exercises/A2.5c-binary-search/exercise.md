# Binary search

Write it iteratively, then find the first index of a target among duplicates, then check against bisect.

## Hints

- Keep lo and hi bounds and look at mid = (lo + hi) // 2, discarding the half that cannot contain the target.
- For the first index among duplicates, do not stop when you find a match; keep searching the left half.
- With a half-open range [lo, hi): if items[mid] < target set lo = mid + 1, otherwise hi = mid. Check lo against bisect.bisect_left.

## Explanation

Each step halves the range, so a million items need about 20 comparisons. The classic bugs are off-by-one bounds and loops that never end; the half-open style with lo = mid + 1 and hi = mid always shrinks the range. bisect_left is the standard library's version, so use it in real code.
