# Lazy chunker

Yield a big file in chunks of N lines. Compare memory use with reading it all.

## Hints

- Open the file and iterate over it: a file object already yields one line at a time.
- itertools.islice(file, n) pulls the next n lines. Stop when it returns an empty list.
- Measure with tracemalloc.start() and tracemalloc.get_traced_memory() around each approach and compare the peak values.

## Explanation

The file object is itself a lazy iterator, and islice takes a bounded slice of it, so only one chunk lives in memory at a time. The walrus loop stops when islice returns an empty list. readlines() builds every line up front, which is why its peak is many times larger.
