# Meeting planner

Convert 9:00 in America/Toronto to Asia/Tokyo and Europe/Paris on dates either side of a daylight-saving change.

## Hints

- Build an aware datetime in America/Toronto with datetime.combine(day, time(9, 0), tzinfo=ZoneInfo(...)).
- astimezone(ZoneInfo('Asia/Tokyo')) converts the same instant into another zone.
- North America changed clocks on 8 March 2026 and Europe on 29 March 2026, so test dates before, between and after those.

## Explanation

Attach the home zone first, then convert; never do offset arithmetic by hand. Between 8 and 29 March the gap to Paris shrinks to five hours because only North America has moved its clocks, which is exactly the kind of bug that slips into meeting invites. Japan has no daylight saving, so its gap changes only when Toronto's does.

## Checklist

- Convert 9:00 in America/Toronto to Asia/Tokyo and Europe/Paris on dates either side of a daylight-saving change
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
