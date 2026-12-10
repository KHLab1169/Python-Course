# Refactor: Tidy a stats function

This function works and its tests pass. Make it read the way an experienced Python developer would write it, without changing what it returns.

Clean up:
- Add up the scores with sum(), not a loop.
- Unpack the best pair in one line instead of best[0] and best[1].

The tests check the result stays the same, and a last check reads your code for those patterns.

## Hints

- sum(score for _, score in pairs) adds the second item of every pair.
- max(pairs, key=lambda pair: pair[1]) returns the first pair with the highest score.
- name, score = ... unpacks the pair in one line.

## Explanation

sum() and max(key=...) replace two loops whose only job was bookkeeping. max keeps the first of equal scores, just like the loop's > did.
