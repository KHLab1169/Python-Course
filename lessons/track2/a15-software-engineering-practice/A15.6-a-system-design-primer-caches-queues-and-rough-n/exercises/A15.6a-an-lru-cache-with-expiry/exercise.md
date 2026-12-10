# An LRU cache with expiry

Complete the class LRUCache, the cache behind functools.lru_cache and most in-memory caches.

Specification:
- LRUCache(capacity, ttl=None); capacity below 1 raises ValueError.
- put(key, value, now=0) stores the value with the time it was stored. If the cache then holds more than capacity items, the least recently used one is dropped.
- get(key, now=0) returns the value, or None when the key is missing or expired. Both get and put count as using a key.
- With a ttl, an item expires when now - time stored >= ttl; an expired item is removed when it is asked for. Reading does not restart the clock.
- hits and misses count the get calls that found or did not find a value; hit_rate() is hits / (hits + misses), or 0.0 before any lookup.
- len(cache) is the number of stored items.

now is passed in so the tests can control time.

Example: with capacity 2, after put a, put b, get a, put c, the cache holds a and c: b was used least recently.

Hint: collections.OrderedDict has move_to_end(key) and popitem(last=False).

## Hints

- Store key -> (value, time stored) in an OrderedDict; the order of the dictionary is the order of use.
- On every successful get and every put, call move_to_end(key); when there are too many items, popitem(last=False) removes the oldest.
- In get, check expiry first: if now - stored >= ttl, delete the item and treat it as a miss.

## Explanation

An LRU cache bets that what was used recently will be used again, which holds for most web traffic, and a time limit bounds how stale an answer can be. Both operations are O(1) because an OrderedDict is a hash table plus a linked list. The hit rate is the number to watch: a cache with a low hit rate adds complexity without saving work. Typical slips: forgetting that a read counts as a use, and letting reads extend the expiry so stale data never leaves.
