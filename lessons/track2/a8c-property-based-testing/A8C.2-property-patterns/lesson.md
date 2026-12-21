# Property patterns

Where good properties come from: round trips, invariants, comparing with a simple reference, idempotence, and how outputs should change when inputs change.

## Idea

"Think of a property" is hard advice to follow on a blank page. In practice, most useful properties come from a handful of patterns, and for most functions at least one of them applies.

A **round trip** pairs a function with its inverse: decoding what you encoded, parsing what you printed, loading what you saved must give back the original. Serialisation code is full of round-trip bugs: special characters, empty values, unusual Unicode. An **invariant** is something an operation must not change: the total of a bill after splitting it, the set of items after a sort, the length of a list after a shuffle.

An **oracle**, or reference implementation, is a slow, obviously correct version to compare against: `sorted(xs, reverse=True)[:k]` for a clever top-k function, a brute-force search for an optimised one, the old code for a refactoring. **Idempotence** says doing it twice is the same as doing it once: normalising, formatting, deduplicating. **Metamorphic** properties relate two runs instead of predicting an output: adding a matching document to a search can only add results, doubling every price doubles the total, filtering an already filtered list changes nothing.

Whatever the pattern, the generator decides what gets tested. For a round trip, that means generating the characters that cause trouble (separators, escapes, spaces, non-ASCII, empty strings), not only letters.

## How

- Round trip: `assert decode(encode(x)) == x`.
- Invariant: `assert sum(split(total, n)) == total`; `assert Counter(shuffle(xs)) == Counter(xs)`.
- Oracle: `assert fast(xs, k) == slow_but_obvious(xs, k)`.
- Idempotence: `assert f(f(x)) == f(x)`.
- Metamorphic: `assert set(search(q, docs)) <= set(search(q, docs + [extra]))`.
- Generate from an alphabet of troublemakers: `"ab =&%+/?é日"`, and lengths starting at 0.

## Common mistakes

**Round-tripping only easy values.** Letters and digits never contain the separator. Put separators, escapes and non-ASCII characters into the generator.

**An oracle that shares the bug.** A reference built from the same helper or the same idea fails the same way. Keep it as simple and different as possible.

**Comparing results that may legitimately differ.** If ties can come back in any order, compare sorted results or counts, not lists.

## Key points

- Round trips, invariants, oracles, idempotence and metamorphic relations cover most functions.
- A slow, obviously correct oracle turns any optimisation into an easy property.
- Metamorphic properties work even when you can't predict the exact output.
- Generators must include the characters and sizes that cause trouble.
