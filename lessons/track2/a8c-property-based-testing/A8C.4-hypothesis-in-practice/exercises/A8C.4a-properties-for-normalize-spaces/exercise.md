# Properties for normalize_spaces

The starter has normalize_spaces(text): it collapses every run of whitespace (spaces, tabs, newlines) to a single space and removes whitespace at both ends, so "  a \t\n b " becomes "a b".

Write Hypothesis tests for it: functions whose names start with test_, decorated with @given. They must all pass on the correct function, and between them catch four broken versions:

- one that only collapses spaces, leaving tabs and newlines,
- one that collapses whitespace but doesn't strip the ends,
- one that replaces double spaces only once, so longer runs survive,
- one that removes all whitespace, joining the words together.

## Hints

- Think in properties, not examples: no whitespace at the ends; no two spaces, tabs or newlines left in the result; the words are the same as text.split(); normalizing twice changes nothing.
- Plain st.text() rarely produces runs of whitespace. Use st.text(alphabet=" \t\nab", max_size=12) so every example is full of them.
- Store the strategy in a name (MESSY = st.text(...)) and reuse it in each @given.

## Explanation

Each property catches a different bug: ends-are-stripped catches the missing strip, single-spaces catches spaces-only and one-pass replacing, and words-are-kept catches joining the words. Idempotence is a cheap extra. The alphabet does the rest: with only whitespace and two letters, every example has runs of mixed whitespace, which is exactly where all four bugs live.
