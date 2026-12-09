# Examples for A3.3

## Worked example: Dates, durations and daylight saving

Clocks in Toronto jump forward on 8 March 2026. Adding a day to an aware datetime keeps the wall-clock time, while adding 24 hours through UTC lands an hour later; pick the one your problem means.

## Example 1: Aware times, conversion and ISO strings

One meeting time converted to three cities, each with its own offset. Stored as an ISO string in UTC, it compares equal to the original, because aware datetimes compare moments, not clock readings. Comparing with a naive value is refused rather than guessed.

## Example 2: The day the clocks change

That day really lasted 25 hours. Adding 24 hours to a local datetime moves the wall clock (same time next day), while adding 24 hours in UTC moves real time and lands an hour earlier on the clock. 1:30 a.m. occurred twice that night; `fold` chooses which one.
