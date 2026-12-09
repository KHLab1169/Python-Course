# Docstring pass

Write Google or NumPy style docstrings for public functions, each with a doctest.

## Hints

- Pick a style (Google or NumPy) and use the same sections everywhere: Args, Returns, Raises, Examples.
- Write the doctest by running the function in the REPL and pasting the session.
- End the module with doctest.testmod() or run python -m doctest file.py -v to see each example pass.

## Explanation

The Args and Returns sections describe the contract, and the Examples make it executable. Including an error case in the doctest documents the exception message as well. A common doctest failure is a repr mismatch, such as expecting hello-world without quotes when the function returns a string.

## Checklist

- Write Google or NumPy style docstrings for public functions, each with a doctest
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
