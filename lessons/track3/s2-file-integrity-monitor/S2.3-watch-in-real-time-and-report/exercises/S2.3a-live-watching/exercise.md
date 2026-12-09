# Live watching

Use watchdog to re-check files as soon as they change, with debouncing so a burst of writes gives one alert.

## Hints

- Write the Debouncer as plain Python with an injectable clock, so you can test it with a fake clock instead of sleeping.
- In the watchdog handler, ignore directories and events that are not real changes (opening or reading a file also produces events on Linux).
- check_paths() should compare only the paths that changed, using the same compare() as the full check.

## Explanation

Filtering to created, modified, deleted and moved events matters: without it, hashing a changed file emits open and close events that trigger another check, forever. The injectable clock makes the timing logic testable in microseconds, and the live test keeps watching after the change to prove there is exactly one report. Importing watchdog inside watch() keeps it an optional dependency.

## Checklist

- Use watchdog to re-check files as soon as they change, with debouncing so a burst of writes gives one alert
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
