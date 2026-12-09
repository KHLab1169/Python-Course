# Practice: An average of any number of values

Write average(*values, ndigits=None) that returns the mean of any number of values.

Specification:
- With no values, return None.
- Otherwise return the sum divided by the count.
- If ndigits is given, round the result to that many decimals.

Examples:
- average(1, 2, 3, 4) returns 2.5
- average(1, 2, 2, ndigits=2) returns 1.67
- average() returns None

Edge cases: ndigits=0 still rounds (average(1, 2, ndigits=0) returns 2.0); a list can be spread in with average(*scores).

## Hints

- *values collects every positional argument into a tuple.
- Parameters after *values can only be given by name, which is what ndigits needs.
- Compare ndigits with None explicitly: 0 is a valid number of digits but is falsy.

## Explanation

*values accepts any number of arguments, and a parameter after it is keyword-only. Testing ndigits is None rather than just ndigits matters, because 0 is falsy yet still means "round".
