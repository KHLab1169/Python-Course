# Safe input

ask_int(prompt, lo, hi) loops until the user enters a valid integer in range. ValueError must never escape.

## Hints

- Use while True and return from inside the loop once the value is valid.
- Wrap only the int(text) call in try/except ValueError, and continue the loop after printing a message.
- After a successful conversion, check lo <= value <= hi before returning.

## Explanation

Only the conversion goes inside try, so an unrelated bug elsewhere is not silently swallowed. The loop has exactly one way out: return with a valid value. Catching a bare except would also hide Ctrl+C, which is why ValueError is named.
