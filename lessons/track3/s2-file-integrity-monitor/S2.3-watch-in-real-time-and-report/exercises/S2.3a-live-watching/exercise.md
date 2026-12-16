# Live watching

Use watchdog to re-check files as soon as they change, with debouncing so a burst of writes gives one alert.

Put the debouncing in a class `Debouncer(quiet=0.5, clock=time.monotonic)`. Its `add(path)` notes a change, and `due()` returns the paths that have been quiet for that many seconds, each of them once.

## Hints

- Write the Debouncer as plain Python with an injectable clock, so you can test it with a fake clock instead of sleeping.
- In the watchdog handler, ignore directories and events that are not real changes (opening or reading a file also produces events on Linux).
- check_paths() should compare only the paths that changed, using the same compare() as the full check.

## Explanation

Filtering to created, modified, deleted and moved events matters: without it, hashing a changed file emits open and close events that trigger another check, forever. The injectable clock makes the timing logic testable in microseconds, and the live test keeps watching after the change to prove there is exactly one report. Importing watchdog inside watch() keeps it an optional dependency.

## Checklist

- Use watchdog to re-check files as soon as they change, with debouncing so a burst of writes gives one alert
- The debouncer is tested with a fake clock, without sleeping
- A burst of writes to one file gives one alert
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
