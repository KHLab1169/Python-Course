# Examples for A9.1

## Worked example: timeit with repeat

Take the minimum of several repeats: it is the run least disturbed by other programs. min() is about ten times faster here because it makes one pass, while sorting does far more work to answer the same question. Times vary by machine.

## Example 1: Reading a profile

The rows are sorted by cumulative time, so `main` and `report` come first, but the function doing the work, with the largest own time and 20,000 calls, is `is_known`: a list search repeated for every row. Changing `known` to a set would remove almost all of it. The real times vary by machine, so the example prints the shares instead.

## Example 2: Measuring a fix properly with repeat

Each snippet ran 200 times in each of five repeats, and the minimum was kept, the most reliable estimate of the true cost. Comparing the best times answers the question with evidence. Exact numbers differ per computer, so only the conclusions are printed.
