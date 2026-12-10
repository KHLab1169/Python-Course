# Examples for A8.5

## Worked example: FizzBuzz, test first

Each test was written before the code that makes it pass, in the order shown. The final refactor changed the body while all four tests stayed green. Run times vary.

## Example 1: A Roman numeral kata, cycle by cycle

Each test forced one new idea: repetition, a second symbol, subtraction, combinations. Somewhere around cycle 4 the special cases become a table, which is the refactor step; after it, the general case in cycle 6 passed without new code. All six are kept as regression tests.

## Example 2: Red, green, refactor on a string calculator

Each version is the simplest code that turns the next red test green; earlier tests stay green. v1 crashes on "1,2", v2 handles commas but not newlines, and v3 generalises with a cleaner structure (also making the empty case fall out naturally). Running every test after every change is what makes the refactor safe.
