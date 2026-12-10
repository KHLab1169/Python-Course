from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

meeting = datetime(2026, 11, 20, 9, 30, tzinfo=ZoneInfo("America/Toronto"))
for city in ["Europe/London", "Asia/Tokyo", "America/Port_of_Spain"]:
    local = meeting.astimezone(ZoneInfo(city))
    print(f"{city:22} {local:%a %d %b %H:%M} (UTC{local:%z})")

stamp = meeting.astimezone(timezone.utc).isoformat()
print("stored as", stamp)
print(datetime.fromisoformat(stamp) == meeting, "- same moment, different zone")

naive = datetime(2026, 11, 20, 9, 30)
try:
    naive < meeting
except TypeError as error:
    print("TypeError:", error)
print(datetime.strptime("20/11/2026", "%d/%m/%Y").date() + timedelta(weeks=2))