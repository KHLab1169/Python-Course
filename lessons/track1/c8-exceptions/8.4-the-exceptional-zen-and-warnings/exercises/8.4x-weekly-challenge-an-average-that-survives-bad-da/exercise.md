# Weekly challenge: An average that survives bad data

This challenge mixes chapter 8: catching an exception, raising your own, and else.

Write safe_average(items) that averages the items that can be turned into numbers and skips the rest.

Specification:
- Convert each item with float(); skip any item that raises ValueError.
- Return the average of the good values, rounded to 2 decimals.
- If no item is a number, raise ValueError with the message "no valid numbers".

Examples:
- safe_average(["3", "x", "4.5", ""]) returns 3.75
- safe_average([10, "20"]) returns 15.0

Edge cases: safe_average([]) and safe_average(["n/a"]) raise ValueError("no valid numbers").

## Hints

- Put only float(item) inside try, and catch ValueError.
- In the except branch use continue to skip the item.
- After the loop, if the list of good values is empty, raise ValueError("no valid numbers").

## Explanation

Keeping the try block to the one risky call means you only catch the error you expect. Without the final check, an empty list would crash with ZeroDivisionError, which says nothing useful about the real problem.
