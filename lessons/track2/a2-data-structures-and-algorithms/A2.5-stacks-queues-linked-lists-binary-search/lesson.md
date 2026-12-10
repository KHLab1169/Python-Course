# Stacks, queues, linked lists, binary search

Build the classic structures by hand and know what the standard library already gives you.

## Idea

The classic data structures are worth building once by hand, so you understand what the standard library gives you and when to use it. A **stack** is last-in, first-out: push and pop at the same end. It models undo history, nested brackets and recursion; a Python list (`append`/`pop`) is a perfect stack. A **queue** is first-in, first-out: add at the back, remove at the front. It models jobs waiting their turn and breadth-first search; use `collections.deque`, not a list.

A **linked list** stores each item in a node that points to the next one. Inserting at the front is O(1) and nothing has to shift, but reaching item n takes n steps. In Python you will rarely need one (deque covers most uses), but nodes-and-pointers is the foundation of trees and graphs, and a favourite interview topic.

**Binary search** finds an item in **sorted** data by comparing with the middle and discarding half the range each step: O(log n). It is easy to get subtly wrong (off-by-one errors, infinite loops), which is why the `bisect` module exists. A **priority queue**, where the smallest item always comes out first, is provided by `heapq`.

## How

- Stack: list with `append` and `pop`; check `if stack:` before popping.
- Queue: `deque` with `append` and `popleft`.
- Linked list: nodes with `value` and `next`; walk with `while node: ... node = node.next`.
- Binary search: `lo, hi = 0, len(a)`; loop while `lo < hi`; compare `a[mid]`; or use `bisect`.
- Priority queue: `heapq.heappush(h, (priority, item))` and `heappop(h)`.
- Know the costs: stack and queue ops O(1); linked list access O(n); binary search O(log n).

## Common mistakes

**Using a list as a queue.** `pop(0)` is O(n). Use deque.

**Binary search on unsorted data.** It returns nonsense silently. Sort first or use a set.

**Writing your own when the library has it.** In real code use list, deque, `bisect` and `heapq`.

## Key points

- Stack (LIFO): list `append`/`pop`; queue (FIFO): deque `append`/`popleft`.
- Linked lists: cheap inserts, slow access; the basis of trees and graphs.
- Binary search halves sorted data each step; prefer `bisect`.
- `heapq` gives a priority queue.
