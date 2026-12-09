# Refactor: Tidy a scores summary

This program works and its tests pass. Make it read the way an experienced Python developer would write it, without changing what it prints.

Clean up:
- Build the passed list with a comprehension.
- Count with len() (or +=), not count = count + 1.
- Check for an empty list with if not passed, not len(passed) == 0.

The tests check the output stays the same, and a last check reads your code for those patterns.

## Hints

- [s for s in scores if s >= 50] replaces the empty list, the loop and the if.
- len(passed) is the count, so the counting loop can go.
- An empty list is false: if not passed: reads as 'if nothing passed'.

## Explanation

Each change removes a step the reader had to simulate in their head. The comprehension states the rule in one line, len() replaces a loop, and if not passed says what it means.
