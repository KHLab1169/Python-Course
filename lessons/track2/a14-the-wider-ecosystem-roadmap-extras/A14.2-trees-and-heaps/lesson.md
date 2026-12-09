# Trees and heaps

Build a binary search tree with insert, lookup and in-order iteration, see why its shape decides its speed, and use heapq for priority queues and top-k problems.

## Idea

A **tree** stores items in nodes that point to children. In a **binary search tree** (BST), every node's left subtree holds smaller values and its right subtree larger ones, so a lookup compares with the root and goes left or right, discarding a whole subtree each time. When the tree is **balanced**, its height is about log2(n) and every operation is O(log n). The catch is the shape: inserting already-sorted data sends every value to the right and the "tree" becomes a linked list of height n. Production code uses self-balancing trees (red-black or AVL trees, as in Java's TreeMap or C++'s std::map) that rotate nodes to keep the height logarithmic.

Walking a BST **in order** (left subtree, node, right subtree) visits the values in sorted order, which is why trees appear wherever ordered data and range queries are needed: database indexes (B-trees, a wide cousin of the BST), file systems and sorted containers. In Python you rarely build one: `dict` and `set` are hash tables (faster for exact lookups, but unordered by value), `bisect` on a sorted list covers many range queries, and the `sortedcontainers` package provides fast sorted collections.

A **heap** is a different tree with a weaker rule: every parent is smaller than its children. That is not enough to search, but it is exactly enough to always know the smallest item, so it is the standard **priority queue**. Python's `heapq` stores the heap in a plain list (the children of index i live at 2i+1 and 2i+2), with O(log n) push and pop and O(1) peek at `heap[0]`. Use it for schedulers, "the k most expensive queries", merging sorted files, and shortest-path algorithms such as Dijkstra's.

## How

- BST lookup and insert: compare, go left or right, stop at None; cost is O(height).
- In-order traversal (left, node, right) yields sorted values.
- Balanced height is about log2(n); sorted inserts give height n.
- `heapq.heappush(h, item)`, `heapq.heappop(h)`, `h[0]` to peek; use `(priority, counter, item)` tuples to break ties.
- `heapq.nlargest(k, data)` and `nsmallest` for top-k; `heapq.merge(*sorted_iterables)` for merging.

## Common mistakes

**Assuming a BST is always O(log n).** Sorted input makes a chain; use a balanced structure or shuffle.

**Recursion on deep trees.** A degenerate tree of 10,000 nodes overflows Python's recursion limit; walk it with a loop and an explicit stack.

**Putting uncomparable items in a heap.** Add a counter as a tie-breaker between the priority and the item.

**Sorting to get the top 3 of a million items.** `heapq.nlargest(3, data)` does it in one pass.

## Key points

- A BST keeps smaller values left and larger right; lookups cost O(height).
- Balanced trees have height about log2(n); sorted inserts ruin an unbalanced one.
- In-order traversal gives sorted output.
- `heapq` is Python's priority queue: O(log n) push and pop, O(1) peek.
