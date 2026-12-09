# Practice: Text to a number, with a default

Write to_number(text, default=None) that converts text to an int if possible, otherwise to a float, otherwise returns default.

Specification:
- Try int first, then float, catching ValueError each time.
- Surrounding spaces are fine (int and float accept them).
- Never let the ValueError escape.

Examples:
- to_number("42") returns 42
- to_number("3.5") returns 3.5
- to_number("abc") returns None
- to_number("abc", 0) returns 0

Edge cases: to_number(" 7 ") returns 7 (an int); to_number("1e3") returns 1000.0.

## Hints

- Use two try/except blocks, one for int and one for float.
- Catch ValueError specifically, not every exception.
- Order matters: try int first, so "42" stays an int.

## Explanation

Trying the stricter conversion first keeps whole numbers as ints, and catching only ValueError means real bugs (such as passing a list) still show up as errors.
