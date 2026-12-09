# Log parser

Parse lines like '2026-10-31 12:00:01 ERROR db: timeout' into named groups and a dict.

## Hints

- Name every part with (?P<name>...): date, time, level, source and message.
- The level is uppercase letters, the source is a word followed by a colon, and the message is everything after it.
- match.groupdict() returns the dict directly; return None for lines that do not match.

## Explanation

Anchoring with ^ and $ makes the pattern describe the whole line, so partial garbage cannot slip through. Named groups make the result self-describing and survive reordering of the pattern. Compiling once at module level avoids re-parsing the pattern for every line of a big log.
