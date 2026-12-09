# Examples for A2.5

## Worked example: A stack for undo, a queue for jobs

list.append and list.pop at the end are O(1), which makes a list a good stack. Removing from the front of a list is O(n), so use deque.popleft for queues.

## Example 1: A stack checks brackets, a queue explores a maze

The stack remembers the most recent unclosed bracket, so a closing bracket must match the top. The queue explores the maze in rings of increasing distance (breadth-first search), so the first time it reaches E is guaranteed to be the shortest route.

## Example 2: A linked list and a hand-written binary search

Inserting at the head is instant and walking the list follows the `next` pointers. The binary search finds 1234 in 1000 items in 10 steps, reports -1 for an odd number that is not there, and handles the first element correctly; the half-open range `[lo, hi)` avoids the usual off-by-one bugs.
