# Event parser

Parse sshd lines (failed password, invalid user, accepted) and nginx combined-format lines into an Event dataclass with time, source IP, kind, user and path. Count lines that do not parse instead of crashing.

Write `parse_line(line, year)`, which returns an `Event` with `time`, `ip`, `kind`, `user` and `path`, or `None` for any other line. SSH lines have no year, so it is passed in; `None` means this year. The kinds are `ssh_failed`, `ssh_invalid_user`, `ssh_accepted` and `http`. `parse_lines(lines, year)` returns the list of events and the number of lines it skipped.

## Hints

- Write one regular expression for sshd lines with three alternatives (Failed, Invalid user, Accepted) and one for the nginx combined format.
- Syslog timestamps have no year, so take a year parameter; strptime with %b %d copes with the double space before single-digit days.
- Return None for lines you do not recognise and count them in parse_lines, so the caller can report how many were skipped.

## Explanation

A frozen dataclass with slots makes events cheap, hashable and impossible to change by accident. Dropping the timezone from nginx times keeps both logs on the same naive wall clock, which is what the rules compare. Opening the file with errors="replace" means one corrupt byte cannot stop a whole analysis, a classic failure in log tools.

## Checklist

- Parse sshd lines (failed password, invalid user, accepted) and nginx combined-format lines into an Event dataclass with time, source IP, kind, user and path
- Both log formats give the same Event fields, with times that include the year
- Single-digit days with two spaces parse correctly
- Count lines that do not parse instead of crashing
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
