# Test first with doctest

Writing tests before code, requirements as tests, and putting runnable examples in docstrings with doctest.

## Idea

A **test** is a small piece of code that checks other code gives the answers you expect. Writing tests changes how you program: instead of running the program and eyeballing the output every time you change something, you run the tests and they tell you in a second whether everything still works. That safety net is what lets you improve code without fear.

**Test-first** programming goes one step further: write the test before the code. Writing "`is_palindrome("Racecar")` should be True" forces you to decide what the function should do (ignore capitals? spaces? punctuation?) before you get lost in how. Then you write just enough code to make the tests pass, and stop. The tests double as a precise, always-up-to-date description of the requirements.

**doctest** is the gentlest way to start. You write examples in a function's docstring exactly as they would look at the `>>>` prompt, and `doctest.testmod()` runs each one and compares the printed result with what you wrote. The examples document the function for readers and test it at the same time.

## How

- Write examples in the docstring: a `>>> call` line followed by the expected output line.
- Run them with `doctest.testmod()` under `if __name__ == "__main__":`, or `python -m doctest file.py -v`.
- No output means every example passed; failures show the expected and actual result.
- Expected output must match exactly, including quotes for strings and the order of items.
- Cover the normal case, edge cases (empty input, zero, one item) and tricky cases.
- Test first: write the examples, watch them fail, then write the code until they pass.

## Common mistakes

**Writing the expected output from memory.** Run the call at the prompt and copy the real result, quotes and all.

**Examples whose output varies.** Dictionary order is stable, but sets, memory addresses and the current time change. Sort or format the output first.

**Only testing the happy path.** Empty input, zero and unusual values are where bugs live.

**Forgetting to run the tests.** Put `doctest.testmod()` under the main guard, or run `python -m doctest -v file.py`.

## Key points

- Tests check that code gives the answers you expect, every time you change it.
- Writing tests first turns vague requirements into precise examples.
- doctest runs the `>>>` examples in docstrings and compares the output exactly.
- Include edge cases; they find most bugs.
