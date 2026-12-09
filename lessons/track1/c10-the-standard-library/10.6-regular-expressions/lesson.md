# Regular expressions

Patterns, character sets, groups, and the re functions search, match, findall, sub and split.

## Idea

A **regular expression** (regex) is a pattern that describes text. Instead of searching for one exact word, you describe its shape: "one or more digits", "a capital letter followed by lower-case letters", "something@something.something". The `re` module finds, extracts, replaces and splits text using those patterns. It is one of the most useful tools for cleaning data and reading log files.

Patterns are built from small pieces. `\d` means any digit, `\w` any letter, digit or underscore, `\s` any whitespace, and `.` any character. Square brackets make a **character set**: `[aeiou]` is one vowel, `[A-Z]` one capital. **Quantifiers** say how many: `+` one or more, `*` zero or more, `?` optional, `{3}` exactly three. `^` and `$` anchor the pattern to the start and end. Round brackets make a **group** that remembers what it matched.

Always write patterns as raw strings, `r"\d+"`, so Python does not treat the backslashes as escapes. Then pick the right function: `search` finds the first match anywhere, `match` only at the start, `fullmatch` the whole string, `findall` every match, `sub` replaces, and `split` splits on a pattern.

## How

- Pieces: `\d` digit, `\w` word character, `\s` whitespace, `.` any character, `\.` a real dot.
- Sets and ranges: `[abc]`, `[0-9]`, `[^0-9]` (not a digit).
- Quantifiers: `+`, `*`, `?`, `{n}`, `{n,m}`. Add `?` after one to make it take as little as possible: `.*?`.
- Groups `( )` capture parts; `m.group(1)`, `m.groups()`; named groups `(?P<name>...)`.
- `re.search`, `re.match`, `re.fullmatch` return a match object or `None`; `re.findall` returns a list.
- `re.sub(pattern, replacement, text)`; `\1` in the replacement refers to group 1. `re.IGNORECASE` ignores case.

## Common mistakes

**Forgetting the `r` prefix.** `"\bword"` contains a backspace character, not `\b`. Always write `r"..."`.

**Using `match` when you mean `search`.** `match` only looks at the very start of the string.

**Greedy matching.** `<.*>` on `<a><b>` matches the whole string. Use `<.*?>` to stop at the first `>`.

**Using `.` for a real dot.** `.` matches any character; write `\.` for a full stop.

**Calling `.group()` on `None`.** Check that the match succeeded first: `if m:`.

## Key points

- Regular expressions describe the shape of text with `\d`, `\w`, `\s`, sets and quantifiers.
- Write patterns as raw strings: `r"..."`.
- `search`, `match`, `fullmatch`, `findall`, `sub` and `split` cover most jobs.
- Groups capture parts of a match and can be reused in replacements.
