# Dates, times and time zones

datetime, timedelta, zoneinfo, naive vs aware values and daylight saving.

## Idea

Dates and times are full of traps, and the `datetime` module gives you the tools to avoid them. `date` is a calendar day, `datetime` a day and time, `timedelta` a duration. Subtracting two datetimes gives a timedelta; adding a timedelta moves a date. `strftime` formats dates as text and `strptime` parses text into dates; for machine-readable text, ISO 8601 (`2026-11-20T14:30:00+00:00`) with `isoformat()` and `fromisoformat()` is the standard.

A datetime without time-zone information is **naive**: it does not say which 14:30 it means. One with a `tzinfo` is **aware** and refers to a single moment. Python refuses to order naive and aware values (`<` raises a TypeError), which is a feature. Careful: `==` between them quietly returns False instead of raising. The rule used by almost every serious system: **store and compute in UTC, convert to local time only for display**. `datetime.now(timezone.utc)` gives the current moment as an aware UTC value.

Real time zones come from `zoneinfo.ZoneInfo("America/Toronto")`, which knows each region's daylight-saving rules. Those rules create oddities: on the day clocks change, a day is 23 or 25 hours long, and some local times happen twice or not at all. Doing arithmetic in UTC sidesteps them.

## How

- `date(2026, 11, 20)`, `datetime(2026, 11, 20, 14, 30, tzinfo=ZoneInfo("Europe/Paris"))`, `timedelta(days=3, hours=2)`.
- `datetime.now(timezone.utc)` for the current moment; avoid `utcnow()` (naive) and plain `now()` for storage.
- `dt.astimezone(ZoneInfo("Asia/Tokyo"))` converts the same moment to another zone.
- `isoformat()` / `fromisoformat()` for storage and APIs; `strftime("%d %b %Y")` for people.
- `strptime(text, "%d/%m/%Y")` parses a known format.
- Compare and subtract aware values only; never mix naive and aware.

## Common mistakes

**Storing naive local times.** They are ambiguous. Store aware UTC values.

**`datetime.utcnow()`.** It returns a naive value that looks like UTC but is not marked as such. Use `datetime.now(timezone.utc)`.

**Fixed offsets like UTC−5 for a region.** Daylight saving changes them. Use `ZoneInfo` names.

## Key points

- `date`, `datetime`, `timedelta`; ISO 8601 for storage, `strftime` for display.
- Naive values have no zone; aware values are real moments.
- Store and calculate in UTC; convert to local only for display.
- `zoneinfo` handles daylight saving, including 23- and 25-hour days.
