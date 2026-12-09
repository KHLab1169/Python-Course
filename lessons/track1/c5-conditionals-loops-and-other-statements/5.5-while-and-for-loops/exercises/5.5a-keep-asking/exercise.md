# Keep asking

Keep asking for a password until the user types the right one, then print how many attempts it took.

## Hints

- You do not know how many tries it will take, so use a while loop.
- Keep a counter that starts at 0 and goes up by one on every guess.
- Loop while guess != secret, asking for input and adding 1 to attempts inside the loop. Give guess a starting value before the loop.

## Explanation

The condition is checked before each pass, so guess needs a value before the loop starts. A common mistake is forgetting to change guess inside the loop, which makes it run forever.
