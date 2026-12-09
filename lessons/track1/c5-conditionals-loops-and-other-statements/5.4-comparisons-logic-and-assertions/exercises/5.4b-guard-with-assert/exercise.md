# Guard with assert

Ask for a percentage and use assert to stop when the value is outside 0 to 100. Try it with 150.

## Hints

- assert takes a condition and an optional message: assert condition, 'message'.
- A chained comparison checks the range in one go: 0 <= percent <= 100.
- Put the assert right after reading the value, then print it.

## Explanation

assert checks something that should always be true and stops loudly when it is not. It is meant for catching programming mistakes: Python can be run with asserts switched off (python -O), so real input checking uses exceptions, covered in chapter 8.
