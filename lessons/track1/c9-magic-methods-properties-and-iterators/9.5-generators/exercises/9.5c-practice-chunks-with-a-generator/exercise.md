# Practice: Chunks with a generator

Write a generator function chunks(items, size) that yields lists of size consecutive items.

Specification:
- Yield lists of length size, in order; the last one may be shorter.
- If size is less than 1, raise ValueError (it is fine if the error appears when iteration starts).
- Work with any iterable, not just lists, and do not build all chunks in advance.

Examples:
- list(chunks([1, 2, 3, 4, 5], 2)) returns [[1, 2], [3, 4], [5]]
- list(chunks("abcdef", 3)) returns [["a", "b", "c"], ["d", "e", "f"]]

Edge cases: an empty input yields nothing; getting the first chunk must not read the whole input.

## Hints

- Collect items into a list; when it reaches size, yield it and start a new one.
- After the loop, yield what is left if it is not empty.
- Check size before the loop.

## Explanation

A generator produces one chunk at a time, so it works on huge or endless inputs; building a list first would try to hold a billion numbers. Forgetting the final partial chunk is the classic bug the uneven-split test catches.
