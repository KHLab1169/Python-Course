# Project: LRU cache

Implement a real cache with O(1) operations.

## Idea

The project is an **LRU cache** (least recently used). A cache keeps the results of expensive work so repeated requests are instant; because memory is limited, it holds at most N entries, and when full it evicts the entry that has gone unused the longest. Both `get` and `put` must be **O(1)**, which is the interesting part.

No single structure does it. A dictionary gives O(1) lookup but no notion of "least recently used". A list can keep usage order, but moving an item to the end is O(n). The classic answer combines a hash map with a **doubly linked list**: the dict maps keys to list nodes, and the list keeps nodes in usage order, so moving a node to the front and removing the tail are both O(1).

In Python, `collections.OrderedDict` packages exactly this combination: `move_to_end(key)` and `popitem(last=False)` are O(1). Building it once with OrderedDict, then once by hand with your own nodes, teaches both the idea and the tools. In real code, the decorator `functools.lru_cache` caches a function's results this way, and `cache_info()` reports hits and misses.

## How

- Operations: `get(key)` returns the value (or None) and marks it recently used; `put(key, value)` inserts or updates, evicting the oldest when full.
- OrderedDict version: `move_to_end(key)` on every access; `popitem(last=False)` to evict.
- Hand-made version: dict of key → node; doubly linked list with dummy head and tail nodes.
- Test eviction order, updates of existing keys and capacity 1.
- `@functools.lru_cache(maxsize=128)` for function results; `.cache_info()`, `.cache_clear()`.

## Common mistakes

**A list for the usage order.** Moving an item is O(n). Use OrderedDict or a linked list.

**Forgetting to mark an item as used on `get`.** Then it is not least-recently-used, just first-in-first-out.

**Caching functions with side effects or mutable arguments.** `lru_cache` requires hashable arguments and assumes the same input gives the same output.

## Key points

- An LRU cache evicts the least recently used entry when full.
- O(1) get and put need a hash map plus a doubly linked list.
- OrderedDict provides both: `move_to_end` and `popitem(last=False)`.
- `functools.lru_cache` caches function results and reports hits and misses.
