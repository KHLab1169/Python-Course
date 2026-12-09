# Refactor: Tidy a word counter

This function works and its tests pass. Make it read the way an experienced Python developer would write it, without changing what it returns.

Clean up:
- Count with get() and a default.
- Build each line with an f-string, not + and str().
- Don't write report = report + ...

The tests check the result stays the same, and a last check reads your code for those patterns.

## Hints

- counts[word] = counts.get(word, 0) + 1 replaces the four-line if/else.
- sorted(counts.items()) gives (word, n) pairs in word order.
- "\n".join(f"{word}: {n}" for word, n in ...) builds the whole report in one go.

## Explanation

get() with a default is the dictionary's own answer to missing keys. join builds the string once instead of copying it on every line, and the f-string shows the line's shape at a glance.
