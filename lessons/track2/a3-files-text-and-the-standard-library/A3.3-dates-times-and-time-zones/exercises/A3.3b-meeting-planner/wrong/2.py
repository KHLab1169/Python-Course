from datetime import date, datetime, time
from zoneinfo import ZoneInfo

from datetime import timedelta, timezone
HOME = timezone(timedelta(hours=-5))
TARGETS = ["Asia/Tokyo", "Europe/Paris"]


def convert(day, at, targets=TARGETS):
    """Return {zone name: local datetime} for a meeting at `at` Toronto time on `day`."""
    start = datetime.combine(day, at, tzinfo=HOME)
    return {name: start.astimezone(ZoneInfo(name)) for name in targets}


if __name__ == "__main__":
    days = [date(2026, 3, 2), date(2026, 3, 10), date(2026, 3, 30)]
    print(f"{'Toronto':<18}" + "".join(f"{z:<20}" for z in TARGETS))
    for day in days:
        local = convert(day, time(9, 0))
        row = f"{day} 09:00 {datetime.combine(day, time(9), HOME):%Z}  "
        row += "".join(f"{dt:%a %H:%M %Z}".ljust(20) for dt in local.values())
        print(row)
    assert convert(date(2026, 3, 2), time(9))["Europe/Paris"].hour == 15
    assert convert(date(2026, 3, 10), time(9))["Europe/Paris"].hour == 14
    assert convert(date(2026, 3, 30), time(9))["Europe/Paris"].hour == 15
    assert convert(date(2026, 3, 30), time(9))["Asia/Tokyo"].hour == 22