# A property suite by hand

merge_intervals(intervals) takes a list of [start, end] pairs (start <= end, whole numbers) and returns a new list in which overlapping or touching intervals are combined, sorted by start: [[5, 8], [1, 3], [2, 4]] gives [[1, 4], [5, 8]], and [[1, 2], [2, 3]] gives [[1, 3]]. It must not change the list it is given.

Write check_merge(merge), which tests a merge function on many generated lists and raises AssertionError as soon as a result is wrong. For a correct merge, it returns without raising.

It runs against a correct merge and five broken ones: one that doesn't sort first, one that doesn't merge touching intervals, one that mishandles an interval inside another, one that returns [[0, 0]] for an empty list, and one that sorts the caller's list in place. Use random.Random with a fixed seed.

## Hints

- Generate 0 to 8 intervals with endpoints from 0 to 20 (sorted([rng.randint(0, 20), rng.randint(0, 20)]) makes a valid pair). Keep a deep copy of the input to check it wasn't changed.
- Check that each output interval is in order, that each starts after the previous one ends (strictly: touching ones should have been merged), and that merging the output again changes nothing.
- Check coverage on half-steps: the set of n / 2 for n in range(41) covered by some interval must be the same for the input and the output.

## Explanation

Each property catches a different bug: strict separation catches touching intervals left apart and an unsorted result, coverage catches a contained interval that cut the end short and the invented [0, 0], and the copy of the input catches in-place sorting. Idempotence is a cheap cross-check. Small endpoints make overlaps, touches and containment appear in almost every generated list.
