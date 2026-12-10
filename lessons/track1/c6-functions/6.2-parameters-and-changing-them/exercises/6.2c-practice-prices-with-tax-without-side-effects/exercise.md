# Practice: Prices with tax, without side effects

Write with_tax(prices, rate) that returns a new list with each price increased by rate percent and rounded to 2 decimals. The original list must not change.

Specification:
- rate is a percentage, such as 15 for 15%.
- Each new price is round(price * (1 + rate / 100), 2).
- Return a new list; never modify prices.

Examples:
- with_tax([10, 20], 15) returns [11.5, 23.0]
- with_tax([4.99], 0) returns [4.99]

Edge cases: an empty list returns []; after the call, the caller's list is exactly as before.

## Hints

- A list comprehension builds a new list and leaves the original alone.
- 15% means multiplying by 1.15, which is 1 + rate / 100.
- Round each price with round(value, 2).

## Explanation

Changing a list passed in as an argument changes the caller's list too, because both names refer to the same object. Returning a new list avoids that surprise, which is why the test checks both the result and the original.
