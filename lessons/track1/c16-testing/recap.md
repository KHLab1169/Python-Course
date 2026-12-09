# Recap: Testing

## Summary

- Writing the test first makes you decide exactly what the code should do.
- doctest runs the >>> examples in docstrings, so documentation and tests stay together.
- unittest groups tests in TestCase classes; setUp gives each test a fresh start.
- assertRaises checks that bad input fails the way it should.
- A linter such as ruff finds unused imports, unused variables and other likely mistakes.
- Measure before you optimise: cProfile shows where the time goes and timeit compares small pieces.

## Functions

| Call | What it does |
| --- | --- |
| doctest.testmod() | Runs the examples in the docstrings of the current module. |
| python -m doctest -v file.py | Runs a file's doctests from the command line. |
| unittest.TestCase | Base class for a group of tests. |
| assertEqual(a, b) | Fails unless a == b. |
| assertAlmostEqual(a, b, places=n) | Compares floats to n decimal places. |
| assertTrue(x) / assertFalse(x) | Fails unless x is true / false. |
| with self.assertRaises(Error): | Fails unless the code inside raises Error. |
| setUp(self) | Runs before every test method. |
| unittest.main() | Finds and runs the tests in the file. |
| python -m unittest -v | Finds and runs every test_*.py file in the folder. |
| ruff check file.py | Lints a file for likely mistakes and style problems. |
| cProfile.run(code) | Runs code and records how long each function takes. |
| pstats.Stats(...).sort_stats(...) | Sorts and prints a profile. |
| timeit.timeit(func, number=n) | Times how long n calls of func take. |

## Next

Chapter 17 uses this measuring to decide when part of a program should be handed to faster code written in C.
