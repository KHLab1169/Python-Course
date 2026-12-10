# Examples for 17.1

## Worked example: A better tool beats faster code

Your times will differ, but the gap will be huge. Before rewriting anything in C, check whether a better data structure or algorithm solves the problem; it usually does, and stays readable.

## Example 1: A better algorithm beats a faster language

Both functions agree, but the pair-by-pair version does millions of comparisons while the set version touches each item once. No language rewrite could close a gap that size; the better idea did it. The exact times vary by computer, so only the comparison is printed.

## Example 2: Built-ins run in C

`sum` and `join` do the same work as the loops, but inside C code, so they win with no extra effort. Choosing the right built-in is the cheapest optimisation there is.
