# Parse

Read a large log lazily, parse each line and count malformed lines.

## Hints

- Reuse the named-group regex from lesson 3.4 as a parse_line function that returns a dict or None.
- Loop over the open file directly so lines are read lazily; open with errors='replace' so one bad byte cannot crash the run.
- Count parsed and malformed lines as you go and return them together with whatever per-line results you need.

## Explanation

Iterating the file object reads one line at a time, so a 10 GB log costs the same memory as a 10 KB one. Counting malformed lines instead of skipping them silently tells you when the log format has changed under you. errors='replace' swaps undecodable bytes for a marker character, which keeps a single corrupt byte from aborting the whole analysis.
