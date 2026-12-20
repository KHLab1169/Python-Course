# Shrink a failing list

Write shrink_list(xs, fails). xs is a list of integers for which fails(xs) is True. Return a list that still fails but can't be simplified any further by one step. A step is any of:

- removing one element,
- setting one element to 0,
- moving one element one step closer to zero (5 becomes 4, -5 becomes -4).

So for the result, fails is True, and for every one-step simplification of the result, fails is False. Don't change the list you were given.

## Hints

- Write a helper that yields every one-step simplification of a list: each removal, then each number set to 0 and moved one step towards zero. Halving is a useful bigger step to try first.
- Loop: go through the simplifications, and as soon as one still fails, make it the current list and start again from the top.
- Stop when a whole pass finds no simplification that fails. Build new lists for candidates (slicing does that), so the original is never changed.

## Explanation

Greedy shrinking with a restart after each success is how simple shrinkers work: it is not guaranteed to find the smallest failing input overall, but the result is locally minimal, and in practice that is almost always small enough to explain the bug. Trying big steps first (removing whole elements, jumping to 0 or halving) makes it fast; the one-step moves at the end make the result exact.
