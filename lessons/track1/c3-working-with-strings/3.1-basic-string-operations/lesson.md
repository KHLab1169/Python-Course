# Basic string operations

Strings are sequences, so indexing, slicing, len, in, + and * all work. Strings cannot be changed in place.

## Idea

A string is a sequence of characters, so everything from chapter 2 applies: indexing, slicing, `len`, `in`, `+` and `*`. Once you see text as "a row of characters with positions", many text problems become simple sequence problems. The first letter is `s[0]`, the file extension is `s[-3:]`, and checking for a word is `"word" in s`.

The big difference from a list is that strings are **immutable**: once made, a string never changes. Operations that seem to change a string actually build a **new** one and leave the original alone. `s.upper()` returns a new upper-case string; `s` itself is the same as before. To keep the result, assign it: `s = s.upper()`.

Immutability sounds limiting but it makes strings safe to share. If two names refer to the same string, neither can surprise the other by changing it. It also means building a long string piece by piece with `+=` in a loop creates many temporary strings; for lots of pieces, collect them in a list and use `"".join(...)` at the end (lesson 3.4).

## How

- `s[i]`, `s[a:b]`, `s[::-1]`, `len(s)`, `"x" in s`, `s + t` and `s * n` all work as for other sequences.
- You cannot assign to `s[i]`; build a new string instead, for example with slices: `s[:i] + "X" + s[i+1:]`.
- Methods like `upper`, `replace` and `strip` return a new string; assign the result to keep it.
- Strings compare character by character using Unicode order, so `"Zebra" < "apple"` (capitals come first).
- `for ch in s:` goes through the characters one at a time.

## Common mistakes

**Calling a method and throwing the result away.** `s.strip()` on its own line does nothing visible. Write `s = s.strip()`.

**Trying to change one character.** `s[0] = "X"` raises a TypeError. Build a new string with slices or `replace`.

**Comparing text with different capitals.** `"Yes" == "yes"` is `False`. Compare lower-case versions: `answer.lower() == "yes"`.

## Key points

- Strings are sequences: indexing, slicing, `len`, `in`, `+` and `*` all work.
- Strings are immutable; methods return new strings, so assign the result.
- Build a modified string from slices rather than assigning to a position.
- Comparisons are case-sensitive and follow Unicode order.
