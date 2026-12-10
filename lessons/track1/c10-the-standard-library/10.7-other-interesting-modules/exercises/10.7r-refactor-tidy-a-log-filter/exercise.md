# Refactor: Tidy a log filter

This function works and its tests pass. Make it read the way an experienced Python developer would write it, without changing what it returns.

Clean up:
- Test the level with in and a tuple, not a chain of ==.
- Join the two nested ifs into one with and.

The tests check the result stays the same, and a last check reads your code for those patterns.

## Hints

- level in ("ERROR", "CRITICAL", "FATAL") replaces the three comparisons.
- An if whose only statement is another if (with no else) is one if joined with and.
- The loop and the append can stay; only the condition changes.

## Explanation

A tuple of allowed values reads like the rule it is and is easy to extend. Joining the ifs removes a level of indentation without changing the logic.
