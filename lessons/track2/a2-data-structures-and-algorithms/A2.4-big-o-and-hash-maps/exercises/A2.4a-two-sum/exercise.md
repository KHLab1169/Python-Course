# Two sum

Find two indices that add to a target in O(n) with a dict. Write the O(n squared) version too and time both.

## Hints

- For each number x you need to know whether target - x has already been seen.
- Store seen values in a dict mapping value to its index; check before inserting the current one.
- The brute force checks every pair with two loops. Time both with timeit on a few thousand numbers where the answer is at the end.

## Explanation

Each dict lookup is O(1) on average, so one pass gives O(n) overall, against O(n^2) for checking every pair. Looking up before inserting stops a number pairing with itself, which is why [3, 3] with target 6 still works. Always time the worst case; on a lucky input both versions look fast.
