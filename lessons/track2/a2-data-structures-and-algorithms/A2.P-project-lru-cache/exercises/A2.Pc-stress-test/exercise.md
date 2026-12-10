# Stress test

Compare both against a naive version across 10,000 random operations.

## Hints

- Write a naive cache that is obviously correct even though it is slow, such as a list of pairs where you move items by popping and appending.
- Generate a random list of get and put operations from a seeded random.Random, run it through every implementation and compare every get result plus the final key order.
- Then time each implementation on the same operations with a large capacity, where the O(n) naive version falls behind.

## Explanation

Comparing against a simple, trusted model catches bugs that hand-written tests miss, because random sequences hit edge cases you would not think to write down. Seeding the generator makes any failure reproducible. A small key space forces lots of hits, updates and evictions, which is where LRU bugs hide.
