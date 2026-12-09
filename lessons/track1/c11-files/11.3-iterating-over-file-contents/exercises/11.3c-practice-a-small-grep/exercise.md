# Practice: A small grep

Write grep(path, word) that returns the lines of a file containing word, case-insensitively, each prefixed with its line number.

Specification:
- Read the file lazily, one line at a time.
- A line matches if word, lower-cased, appears in the line, lower-cased.
- Return a list of strings in the form "3: the matching line", without the newline.

Examples:
- for a file with the lines "ERROR disk full", "ok" and "error: timeout", grep(path, "error") returns ["1: ERROR disk full", "3: error: timeout"]

Edge cases: no matches returns []; a missing file raises FileNotFoundError (do not hide it).

## Hints

- Loop over the file object with enumerate(f, start=1).
- Compare lower-cased versions of both the word and the line.
- Do not catch FileNotFoundError: a missing file should be reported.

## Explanation

Iterating over the file reads it lazily, so grep works on logs of any size. Lower-casing both sides makes the match case-insensitive, and letting the missing-file error through tells the caller about a real problem instead of pretending there were no matches.
