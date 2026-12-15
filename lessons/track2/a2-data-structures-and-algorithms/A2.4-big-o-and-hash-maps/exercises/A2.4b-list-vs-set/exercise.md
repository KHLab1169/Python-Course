# list vs set

Time membership tests at 10, 10,000 and 1,000,000 elements for a list and a set. Tabulate the results.

## Hints

- Build data = list(range(n)) and a set of the same values for each size.
- Use timeit.timeit(lambda: target in data, number=reps) and divide by reps to get the time per lookup.
- Pick target = n - 1, the worst case for a list, and print one row per size with aligned columns.

## Explanation

A list membership test scans items one by one, so its time grows with n. A set hashes the value and jumps almost straight to it, so its time stays flat. At 10 items the difference is small; at a million the set is thousands of times faster. Build the set once, outside the timing, or you measure construction instead of lookup.

## Checklist

- Time membership tests at 10, 10,000 and 1,000,000 elements for a list and a set
- The target is the last element, the worst case for a list
- The times are per lookup (divided by the number of repetitions), in aligned columns
- Tabulate the results
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
