# Sorting, searching and Big-O

Read code for its cost in Big-O terms, write merge sort and binary search yourself, and know when the built-in sorted() and the bisect module already do the job.

## Idea

**Big-O notation** describes how the work a piece of code does grows as its input grows, ignoring constant factors. A loop over the input once is O(n): double the data, double the time. A loop inside a loop over the same data is O(n²): double the data, four times the time. Halving the problem at every step, as binary search does, is O(log n): a million items need about 20 steps and a billion about 30. Interviewers ask about it because it predicts which code survives real data volumes, long before you profile anything.

The everyday Python operations have known costs worth memorising: indexing a list, appending to it and looking a key up in a `dict` or `set` are O(1) on average; `x in some_list`, `list.index`, `list.insert(0, x)` and `min`/`max` are O(n); `sorted()` is O(n log n). A surprising number of slow programs are a hidden O(n) inside a loop, such as `if item in seen_list:` where `seen` should have been a set.

**Sorting algorithms** come up in interviews and roadmaps because they teach divide and conquer. **Merge sort** splits the list in half, sorts each half, then merges two sorted lists in one pass: log n levels of n work each, so O(n log n), and it is **stable** (equal items keep their order). Python's own `sorted()` uses Timsort, a merge-sort hybrid that is also stable and very fast on data that is partly sorted already. **Binary search** finds a value in sorted data by comparing with the middle and discarding half; the standard library's `bisect` module does it in C. In real code you call `sorted()` and `bisect`; writing them yourself once is how you understand their cost and their edge cases.

## How

- Count the loops over the input: one is O(n), nested is O(n²), halving is O(log n), sorting is O(n log n).
- Replace `x in list` inside a loop with a set or dict built once: O(n²) becomes O(n).
- Sort once, then search many times with `bisect.bisect_left` (O(log n) per search).
- Use `sorted(items, key=...)`; it is stable, so sort by the secondary key first, then the primary.
- `bisect_left` returns the insertion point; check `i < len(a) and a[i] == x` to know whether x is there.

## Common mistakes

**`x in list` inside a loop.** Each check is O(n), so the loop becomes O(n²). Build a set once.

**Binary search on unsorted data.** It silently gives wrong answers; sort first, or keep the data sorted with `bisect.insort`.

**Re-sorting inside a loop.** Sorting is O(n log n); sort once outside the loop, or use a heap if you need the smallest item repeatedly.

**Off-by-one in hand-written binary search.** Use a half-open range `[lo, hi)` with `while lo < hi`, or just use `bisect`.

## Key points

- Big-O predicts how work grows with input: O(1), O(log n), O(n), O(n log n), O(n²).
- Sets and dicts give O(1) membership; lists give O(n).
- Merge sort and Timsort are O(n log n) and stable.
- Binary search is O(log n) but needs sorted data; `bisect` does it for you.
