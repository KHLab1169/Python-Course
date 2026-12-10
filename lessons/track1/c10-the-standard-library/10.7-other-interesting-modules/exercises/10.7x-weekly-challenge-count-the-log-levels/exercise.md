# Weekly challenge: Count the log levels

This challenge mixes chapter 10: a regular expression and a sorted summary.

Write level_counts(lines) that counts log lines by level.

Specification:
- A log line starts with a level in square brackets made of capital letters, like [ERROR] disk full.
- Lines that do not start that way are ignored.
- Return a dictionary of level: count, with its keys in alphabetical order.

Examples:
- level_counts(["[INFO] up", "[ERROR] disk", "[INFO] ok", "no level"]) returns {"ERROR": 1, "INFO": 2}

Edge cases: "x [WARN] late" does not count (the level must come first); an empty list returns {}.

## Hints

- Square brackets are special in a pattern, so escape them: r"\[([A-Z]+)\]".
- re.match only matches at the start of the string; re.search looks anywhere.
- dict(sorted(counts.items())) builds a new dictionary with the keys in order.

## Explanation

match() anchors at the start, which is exactly the rule here; search() would also count levels in the middle of a line. Dictionaries keep insertion order, so building one from sorted items gives sorted keys.
