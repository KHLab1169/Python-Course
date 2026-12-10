# Global trap

Show a function that fails because it assigns to a global name, then fix it by passing the value in and returning the result.

## Hints

- Write a function that does score = score + points, where score is a global. Call it once and read the error, then comment the call out.
- Python sees the assignment and decides score is local to the function, so reading it on the right-hand side fails.
- Fix it by passing the current score in as a parameter and returning the new score.

## Explanation

Python decides which names are local before the function runs: any name assigned in the function is local everywhere in it. global score would also make it work, but passing values in and returning results keeps functions easy to test and reuse.
