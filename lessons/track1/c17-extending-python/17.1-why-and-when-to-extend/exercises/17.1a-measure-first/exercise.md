# Measure first

Time a plain loop that sums the squares up to 10 million, then sum() with a generator expression, and record both.

## Hints

- Use time.perf_counter() before and after each version and subtract to get the seconds.
- Version one: total = 0 and a for loop over range(10_000_000) that adds i * i. Version two: sum(i * i for i in range(10_000_000)).
- Check that both totals are equal, then print both times with two decimals.

## Explanation

On most computers sum() with a generator is a little faster, because the adding happens inside Python's C code, but the difference is small: both versions still do ten million Python steps. When a job like this is truly too slow, that is the moment for tools that do the whole loop in C, such as NumPy or a C extension. Run each test more than once; the first run is often slower.
