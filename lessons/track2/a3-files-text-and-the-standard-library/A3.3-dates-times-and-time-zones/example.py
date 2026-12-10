from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

launch = date(2026, 3, 1)
print(launch + timedelta(days=45))
print((date(2026, 12, 25) - launch).days, "days until Christmas")

print(datetime(2026, 3, 7, 12, 0).tzinfo)       # naive: no time zone

toronto = ZoneInfo("America/Toronto")
start = datetime(2026, 3, 7, 12, 0, tzinfo=toronto)   # aware
wall = start + timedelta(days=1)                 # same clock time next day
exact = (start.astimezone(timezone.utc) + timedelta(hours=24)).astimezone(toronto)
print(wall.isoformat())
print(exact.isoformat())

stamp = datetime.fromisoformat("2026-10-31T19:00")
print(stamp.strftime("%A %d %B, %H:%M"))