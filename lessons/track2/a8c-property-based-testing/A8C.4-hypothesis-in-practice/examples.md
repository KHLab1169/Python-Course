# Examples for A8C.4

## Worked example: Hypothesis finds and shrinks a bug

This example needs Hypothesis installed, so run it on your computer (pip install hypothesis). The property looks safe for any list of numbers, but Hypothesis tries the simplest input first, the empty list, where mean divides by zero. The report names the falsifying example, so the missing case is obvious.

## Example 1: Shaping inputs, assume and @example

Also for your computer. The strategy kept the numbers non-negative without throwing anything away, assume removed the one case the property doesn't cover, and the pinned @example ran first on every run, whatever Hypothesis generated afterwards.
