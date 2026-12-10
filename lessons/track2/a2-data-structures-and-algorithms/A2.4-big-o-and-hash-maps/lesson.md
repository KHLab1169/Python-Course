# Big-O and hash maps

Time and space complexity, amortised cost, how dicts and sets work, and measuring with timeit.

## Idea

**Big-O notation** describes how the work an algorithm does grows as its input grows, ignoring constant factors. O(1) is constant (a dictionary lookup), O(log n) grows very slowly (binary search), O(n) grows in proportion (one pass over a list), O(n log n) is the cost of a good sort, and O(n²) is a loop inside a loop over the same data. The difference only shows at scale: at n = 1,000, an O(n²) algorithm does a million steps where O(n) does a thousand; at n = 1,000,000 it is a trillion versus a million.

Python's built-in structures have costs worth knowing. A list is an array: indexing and `append` are O(1) (append is **amortised** O(1), since the list occasionally reallocates but the average stays constant), but `x in list`, `insert(0, x)` and `pop(0)` are O(n). Dicts and sets are **hash tables**: lookup, insertion and membership are O(1) on average, because the key's hash points straight at its slot.

So the most common optimisation in Python is not clever code but the right container: turning repeated list searches into set lookups often turns O(n²) into O(n). Always confirm with measurement (`timeit`), because constant factors and real data matter too.

## How

- O(1) dict/set lookup, list index, append; O(n) list search, insert/pop at front, `in` on a list.
- O(n log n) sorting; O(log n) binary search with `bisect` on sorted data.
- A loop inside a loop over the same data is usually O(n²).
- Replace repeated `x in some_list` with a set built once.
- Space matters too: building a full list costs O(n) memory; a generator costs O(1).
- Measure with `timeit`, comparing at two or three input sizes to see the growth.

## Common mistakes

**`if x in big_list` inside a loop.** That is O(n²). Build a set once.

**Assuming faster-looking code is faster.** Measure with `timeit` at several sizes.

**Optimising code that runs once on ten items.** Big-O matters at scale; clarity matters always.

## Key points

- Big-O describes growth: O(1), O(log n), O(n), O(n log n), O(n²).
- Lists are fast at the end and slow to search; dicts and sets look up in O(1).
- Replacing list searches with set lookups is the commonest big win.
- Confirm with `timeit` at increasing sizes.
