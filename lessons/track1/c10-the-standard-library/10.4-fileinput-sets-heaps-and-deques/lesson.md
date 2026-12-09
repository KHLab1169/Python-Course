# fileinput, sets, heaps and deques

Processing lines from several files with fileinput, set operations, the heapq module, and collections.deque.

## Idea

The standard library has ready-made data structures for jobs that lists handle badly. A **set** is an unordered collection with no duplicates. Testing membership in a set is fast no matter how big it is, and sets support the operations from maths: union `|` (in either), intersection `&` (in both), difference `-` (in the first but not the second) and symmetric difference `^` (in exactly one).

A **heap** (the `heapq` module) keeps a list arranged so the smallest item is always at position 0, and adding or removing items stays fast. It is the tool for "always take the smallest next" (task queues by priority) and "give me the top 5 of a million" (`heapq.nlargest`). A **deque** (`collections.deque`, "deck") is a double-ended queue: adding and removing at **both** ends is fast, while a list is slow at the front. With `maxlen` it keeps only the latest items.

**fileinput** reads lines from several files (or from standard input) as one continuous stream, telling you which file and line number you are on. It is handy for small command-line tools that process every file you name.

## How

- Sets: `{1, 2, 3}` or `set(iterable)`; `set()` for empty. `add`, `discard`, `in`, `|`, `&`, `-`, `^`.
- Set items must be immutable (like dictionary keys); `frozenset` is a set that cannot change.
- `heapq.heappush(h, x)`, `heapq.heappop(h)` (smallest first), `heapq.nlargest(n, items)`, `heapq.nsmallest(n, items)`.
- Push `(priority, item)` tuples to order by priority.
- `deque(maxlen=n)`: `append`, `appendleft`, `pop`, `popleft`, `rotate`; old items fall off when full.
- `fileinput.input(files)` loops over lines of several files; `fileinput.filename()` and `filelineno()` say where you are.

## Common mistakes

**Writing `{}` for an empty set.** That is an empty dictionary. Use `set()`.

**Expecting a set to keep order.** It does not. Sort it, or use a dictionary's keys if you need unique items in insertion order.

**Using `list.pop(0)` for a queue.** It gets slow for long lists. Use `deque.popleft()`.

**Thinking a heap list is sorted.** Only `h[0]` is guaranteed to be the smallest. Pop items to get them in order.

## Key points

- Sets hold unique items with fast membership and `| & - ^` operations.
- `heapq` always hands back the smallest item and finds top-n quickly.
- `deque` is fast at both ends; `maxlen` keeps the most recent items.
- `fileinput` treats several files as one stream of lines.
