# Why and when to extend

Using Python for most of a program and something faster for the hot spot, and why you measure before you optimise.

## Idea

Python is not the fastest language at raw number crunching, and it does not need to be for most programs. Typical programs spend their time waiting for files, networks, databases or users, and there Python is as fast as anything else. Where speed does matter, the usual pattern is **Python for most of the program, something faster for the hot spot**: a small piece of code, found by profiling, that runs millions of times.

Before reaching for another language, look at the algorithm and the data structure. Replacing a list search with a set lookup, or a nested loop with a dictionary, often gives a speed-up of hundreds of times, far more than rewriting the same slow algorithm in C. Built-in functions like `sum`, `sorted`, `max` and `str.join` already run in fast C code, so using them instead of hand-written loops is a free win.

Only when the algorithm is already good and the profile still points at one function is it time to **extend** Python: libraries like NumPy that do the heavy loops in C, compiled extensions written in Cython or C, or C libraries called through `ctypes` (next lesson). The key word in all of this is **measure**: profile before, profile after.

## How

- Profile first to find the hot spot (lesson 16.3).
- Try a better algorithm or data structure: sets and dictionaries for lookups, sorting once instead of searching repeatedly.
- Use built-ins (`sum`, `min`, `max`, `sorted`, `join`, comprehensions); they run in C.
- For numeric arrays, NumPy performs whole-array operations in C.
- Only then consider C extensions, Cython, or `ctypes` for existing C libraries.
- Keep a simple, correct version and tests, so you can check the fast version gives the same answers.

## Common mistakes

**Rewriting in C before profiling.** You may speed up a part that was never slow.

**Optimising the language instead of the algorithm.** An n² algorithm stays slow in any language.

**Writing manual loops for things built-ins do.** `sum`, `max`, `sorted` and `join` are faster and clearer.

**Throwing away the simple version.** Keep it as a reference, and compare the fast version's results against it in tests.

## Key points

- Most programs are not slowed by Python itself; measure before optimising.
- A better algorithm or data structure is the biggest win.
- Built-ins and libraries like NumPy run their loops in C.
- Extend Python only for the measured hot spot, and keep tests to check the fast version.
