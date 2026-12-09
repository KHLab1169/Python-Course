# Examples for A2.P

## Worked example: The standard library's own LRU cache

With room for two results, asking for 4 evicts 3, the least recently used, so the final 3 has to be computed again. Your own cache in this project behaves the same way.

## Example 1: An LRU cache with OrderedDict

Reading "a" made it recently used, so adding "c" evicted "b", the least recently used. Every operation is O(1): OrderedDict is internally a hash map plus a doubly linked list.

## Example 2: The standard library version and its statistics

Without caching, `fib(80)` would take longer than the age of the universe; with it, each value is computed once (81 calls). The small cache shows eviction: 2 was a hit, then adding 4 pushed out 3, so 3 had to be computed again.
