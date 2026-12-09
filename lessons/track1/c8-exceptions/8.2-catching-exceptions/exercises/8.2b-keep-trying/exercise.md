# Keep trying

Ask for a whole number in a loop until the user enters one, using try and except instead of checks.

## Hints

- Use while True: so the loop repeats until you deliberately leave it.
- Inside the loop, try int(text). If it works, break out of the loop.
- In except ValueError: print a message; the loop then asks again by itself.

## Explanation

Rather than checking the text yourself, which is hard to get right for every case, you let int() try and react when it fails. break sits after the conversion, so the loop only ends once int() has succeeded. A common mistake is putting break before the conversion, which leaves the loop even when the input was bad.
