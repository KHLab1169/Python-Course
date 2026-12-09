# Twenty problems

Solve 20 timed problems across arrays, hashing, two pointers, stacks, binary search and trees.

## Hints

- Group problems by pattern (hashing, two pointers, sliding window, stack, binary search, intervals, trees, graphs). Learning the pattern is what transfers to new problems.
- Time-box each problem to 25 minutes. If you are stuck at 15, read one hint, not the solution, and redo the problem from scratch two days later.
- For every solution, write asserts for the edge cases (empty input, one element, duplicates, no answer) and state time and space complexity in a comment.

## Explanation

Every solution here is one of a handful of patterns: a hash map to remember what you have seen, two pointers on sorted data, a window that grows and shrinks, a stack of unresolved items, or halving a search space. Recognising the pattern is most of the work. The asserts deliberately include the edge cases interviewers probe: empty input, duplicates, no answer and the 'abba' case that breaks naive sliding windows.

## Checklist

- Solve 20 timed problems across arrays, hashing, two pointers, stacks, binary search and trees
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
