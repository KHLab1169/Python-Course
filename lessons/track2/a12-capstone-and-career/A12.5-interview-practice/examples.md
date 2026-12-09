# Examples for A12.5

## Worked example: Brute force first, then improve

Interviewers score the process as much as the answer: clarify, state a correct slow version, improve it, then test edge cases out loud. The brute force doubles as a checker for the fast version.

## Example 1: From brute force to a pattern: the two-sum problem

The interview narrative: state the brute force and its O(n²) cost, then notice that for each number you need to know whether its complement was seen before, which a dictionary answers in O(1). Testing both versions against each other on normal and edge cases (duplicates, no answer, an empty list, negatives) shows the interviewer you verify your own work.

## Example 2: A sliding window, with the reasoning written down

The docstring captures what you would say aloud: the invariant (the window holds unique characters), how it is maintained, and why the cost is linear. The test inputs cover the classic traps: all-same characters, the empty string, and "dvdf", where the left edge must jump correctly.
