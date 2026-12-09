# Examples for A14.2

## Worked example: heapq: a priority queue and the top three

A heap keeps the smallest item at index 0, and push and pop each cost O(log n), so it is the standard priority queue. Tuples compare item by item, so (priority, name) pops by priority and breaks ties by name. nlargest and nsmallest find the top k without sorting everything.

## Example 1: Why the tree's shape decides its speed

The same 500 values give a tree about 20 levels deep when inserted in random order, but a chain 500 deep when inserted in sorted order, so every lookup in the second tree is a linear scan. Self-balancing trees exist to make the first case guaranteed instead of lucky.

## Example 2: A task scheduler with heapq and a tie-breaking counter

Dictionaries cannot be compared with `<`, so two tasks with the same priority would crash `heappush` if the tuple went straight from priority to task. The counter in the middle breaks ties in insertion order, so equal priorities come out first in, first out. The `queue.PriorityQueue` class wraps the same idea with locking for threads.
