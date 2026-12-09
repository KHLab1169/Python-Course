from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

tz = ZoneInfo("America/Toronto")
before = datetime(2026, 11, 1, 0, 0, tzinfo=tz)          # clocks go back at 2:00 that night
after = datetime(2026, 11, 2, 0, 0, tzinfo=tz)
print("calendar day length:", (after.astimezone(timezone.utc) - before.astimezone(timezone.utc)))

wall = before + timedelta(hours=24)
real = (before.astimezone(timezone.utc) + timedelta(hours=24)).astimezone(tz)
print("+24h on the wall clock:", f"{wall:%d %b %H:%M %Z}")
print("+24h of real time:     ", f"{real:%d %b %H:%M %Z}")

first = datetime(2026, 11, 1, 1, 30, tzinfo=tz, fold=0)
second = datetime(2026, 11, 1, 1, 30, tzinfo=tz, fold=1)
print("1:30 happened twice:", f"{first:%H:%M %Z}", "and", f"{second:%H:%M %Z}",
      "-", second.astimezone(timezone.utc) - first.astimezone(timezone.utc), "apart")