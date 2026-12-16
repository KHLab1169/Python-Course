# Meeting planner

Convert 9:00 in America/Toronto to Asia/Tokyo and Europe/Paris on dates either side of a daylight-saving change.

Write a function convert(day, at) that takes a date and a time in Toronto, and returns a dictionary with the aware local datetime for each of the two zones: {"Asia/Tokyo": ..., "Europe/Paris": ...}. Then call it for dates before, between and after the two clock changes, and print the results.

## Hints

- Build an aware datetime in America/Toronto with datetime.combine(day, time(9, 0), tzinfo=ZoneInfo(...)).
- astimezone(ZoneInfo('Asia/Tokyo')) converts the same instant into another zone.
- North America changed clocks on 8 March 2026 and Europe on 29 March 2026, so test dates before, between and after those.

## Explanation

Attach the home zone first, then convert; never do offset arithmetic by hand. Between 8 and 29 March the gap to Paris shrinks to five hours because only North America has moved its clocks, which is exactly the kind of bug that slips into meeting invites. Japan has no daylight saving, so its gap changes only when Toronto's does.
