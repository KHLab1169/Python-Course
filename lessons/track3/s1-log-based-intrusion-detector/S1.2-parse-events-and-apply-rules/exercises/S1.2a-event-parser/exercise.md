# Event parser

Parse sshd lines (failed password, invalid user, accepted) and nginx combined-format lines into an Event dataclass with time, source IP, kind, user and path. Count lines that do not parse instead of crashing.

## Hints

- Write one regular expression for sshd lines with three alternatives (Failed, Invalid user, Accepted) and one for the nginx combined format.
- Syslog timestamps have no year, so take a year parameter; strptime with %b %d copes with the double space before single-digit days.
- Return None for lines you do not recognise and count them in parse_lines, so the caller can report how many were skipped.

## Explanation

A frozen dataclass with slots makes events cheap, hashable and impossible to change by accident. Dropping the timezone from nginx times keeps both logs on the same naive wall clock, which is what the rules compare. Opening the file with errors="replace" means one corrupt byte cannot stop a whole analysis, a classic failure in log tools.

## Checklist

- Parse sshd lines (failed password, invalid user, accepted) and nginx combined-format lines into an Event dataclass with time, source IP, kind, user and path
- Count lines that do not parse instead of crashing
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
