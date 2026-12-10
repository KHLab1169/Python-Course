# Refactor: Tidy a file reader

This function works and its tests pass. Make it read the way an experienced Python developer would write it, without changing what it returns.

Clean up:
- Open the file with with, so it is closed for you.
- Collect the names and join them, instead of adding to a string and cutting the last comma off.

The tests check the result stays the same, and a last check reads your code for those patterns.

## Hints

- with open(path, encoding="utf-8") as f: closes the file even if something fails halfway.
- A comprehension with an if collects the stripped, non-empty names.
- ", ".join(names) puts the commas only between names, so nothing needs cutting off.

## Explanation

with removes the close() you could forget, and join removes the trailing-comma hack. Both are the standard shapes for these two jobs.
