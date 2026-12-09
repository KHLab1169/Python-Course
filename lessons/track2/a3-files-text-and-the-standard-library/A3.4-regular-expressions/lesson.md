# Regular expressions

Patterns, groups, named groups, greedy vs lazy matching, re.compile and verbose mode.

## Idea

A **regular expression** is a small pattern language for matching text: "four digits, a dash, two digits" is `\d{4}-\d{2}`. Python's `re` module offers `re.search` (first match anywhere), `re.fullmatch` (the whole string must match, ideal for validation), `re.findall`/`finditer` (all matches), `re.sub` (replace) and `re.split`. Always write patterns as **raw strings** (`r"\d+"`) so backslashes reach the regex engine untouched.

**Groups** in parentheses capture parts of a match; **named groups** `(?P<year>\d{4})` make the result readable: `m["year"]` or `m.groupdict()`. Quantifiers (`*`, `+`, `?`, `{2,5}`) are **greedy** by default: they match as much as possible and then back off. Adding `?` (`.*?`, `+?`) makes them **lazy**, matching as little as possible, which is usually what you want between delimiters.

For a pattern used repeatedly, `re.compile` builds it once. For complex patterns, `re.VERBOSE` allows whitespace and comments inside the pattern, turning an unreadable line into a documented one. And know when to stop: regexes are great for tokens, log lines and validation, but not for parsing nested formats like HTML or JSON, which have real parsers.

## How

- Classes: `\d` digit, `\w` word character, `\s` whitespace, `.` anything but newline, `[A-Za-z]`, `[^,]` not a comma.
- Anchors: `^` start, `$` end, `\b` word boundary.
- Quantifiers: `*` 0+, `+` 1+, `?` 0 or 1, `{m,n}`; add `?` for lazy.
- Groups: `( )` capture, `(?P<name> )` named, `(?: )` group without capturing.
- `re.fullmatch` for validation; `finditer` for match objects with positions.
- `re.compile(pattern, re.VERBOSE | re.IGNORECASE)`; `re.sub(pattern, repl, text)` with `\g<name>` or a function.

## Common mistakes

**Forgetting the `r` prefix.** `"\b"` is a backspace character, not a word boundary. Use raw strings.

**`re.match` for validation.** It only anchors the start. Use `fullmatch`.

**Regexes for HTML or JSON.** Use a real parser.

## Key points

- Raw strings, then `search`, `fullmatch`, `findall`/`finditer`, `sub`, `split`.
- Named groups make matches readable.
- Quantifiers are greedy; add `?` for lazy.
- Compile reused patterns; use `re.VERBOSE` to document complex ones.
