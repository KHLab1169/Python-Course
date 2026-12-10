# Merge sort and binary search

Write two functions without sorted(), list.sort(), heapq or bisect.

merge_sort(items, key=None) returns a new sorted list:
- Split the list in half, sort each half the same way, then merge the two sorted halves.
- key works like sorted()'s key: compare key(item), or the item itself when key is None.
- The sort is stable: items with equal keys keep their original order.
- The input list is never changed, and even a one-item list comes back as a new list.

binary_search(items, target) takes a sorted sequence and returns the index of the first item equal to target, or -1:
- Keep a range [lo, hi) and halve it each step, so a million items need about 20 looks.
- With duplicates, return the first one: binary_search([1, 2, 2, 2, 3], 2) is 1.
- It must work on any sequence with len() and indexing, not only lists, and must not slice it.

Examples: merge_sort([5, 2, 9, 1, 5, 6]) gives [1, 2, 5, 5, 6, 9]; binary_search([1, 3, 5, 7], 4) gives -1.

## Hints

- merge_sort: a list of 0 or 1 items is already sorted (return a copy); otherwise sort items[:mid] and items[mid:] recursively.
- Merge with two indexes i and j, taking from the left half while key(left[i]) <= key(right[j]); the <= keeps the sort stable. Add whatever is left over at the end.
- binary_search: keep lo = 0, hi = len(items); while lo < hi, look at mid = (lo + hi) // 2, then move lo past mid when items[mid] < target, otherwise set hi = mid. At the end, check items[lo] == target.

## Explanation

Merge sort does O(n log n) work at every size because each level of splitting does n comparisons and there are log n levels; taking from the left half on ties is what makes it stable, which is why Python's own sort (Timsort) is stable too. The binary search form that moves hi down on equality finds the first occurrence instead of any occurrence, the same rule as bisect_left. Typical slips: using < in the merge (unstable), returning mid as soon as it matches (not the first duplicate), and slicing the sequence in binary search (which copies data and costs O(n)).
