# Vectorise

Rewrite three loops over lists as NumPy operations and time them.

## Hints

- Pick three loops with different shapes: a reduction (sum of something), an element-wise transform with a condition, and a calculation over pairs or rows.
- Replace if-statements with boolean masks or np.where, and running totals with .sum(), .mean() or np.cumsum. Check the two versions agree with np.allclose before timing anything.
- Use timeit.timeit(lambda: f(data), number=...) on the same input, at a size big enough to matter (a million elements), and report the ratio.

## Explanation

Masks (a[a > 0]) and np.where replace if-statements, and axis-aware reductions replace accumulator loops. Speedups of 10 to 100 times are typical because the loop runs in C over a contiguous block of numbers instead of over Python objects. Always check that the results match before timing: a fast wrong answer is a common outcome when a mask or axis is off by one dimension.

## Checklist

- Rewrite three loops over lists as NumPy operations and time them
- np.allclose (or ==) shows each NumPy version gives the same result as its loop
- There are no Python loops left in the NumPy versions, and the speedups are measured
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
