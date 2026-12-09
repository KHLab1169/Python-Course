# Split work for a process pool

Write two functions. The pool is passed in, so the same code runs with a real ProcessPoolExecutor on your computer and with a stand-in pool in the tests.

chunks(items, workers):
- Split items (any iterable) into at most workers contiguous chunks, as lists, keeping the order.
- Chunk sizes differ by at most one, with the bigger chunks first: 10 items for 3 workers gives sizes 4, 3, 3.
- Never return an empty chunk: 2 items for 5 workers gives [[a], [b]], and no items gives [].
- workers below 1 raises ValueError.

parallel_sum(numbers, workers, executor):
- Call executor.map exactly once, with the built-in sum and the list of chunks, so each worker adds up one chunk.
- Return the sum of the partial sums.

Example: chunks([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3) gives [[1, 2, 3, 4], [5, 6, 7], [8, 9, 10]], and parallel_sum(range(1, 101), 4, pool) is 5050.

The browser runs Python in a single thread, so the starter's ProcessPoolExecutor demo only runs on your computer (under if __name__ == "__main__":, which protects it on Windows and macOS too, with the import inside it so the page can still load your code).

## Hints

- Turn items into a list first, then n = min(workers, len(items)) is the number of chunks; return [] when it is 0.
- divmod(len(items), n) gives the base size and how many chunks get one extra item; give the extras to the first chunks.
- parallel_sum is one line: sum(executor.map(sum, chunks(numbers, workers))).

## Explanation

Sending work to another process costs time (the data is pickled and copied), so pools work best with a few large chunks rather than one task per item, which is what chunks does and what executor.map's chunksize argument does for you. Passing the executor in keeps the function testable and lets the caller choose threads for waiting or processes for computing. Typical slips: empty chunks when there are more workers than items, and summing in the main process without using the pool at all.
