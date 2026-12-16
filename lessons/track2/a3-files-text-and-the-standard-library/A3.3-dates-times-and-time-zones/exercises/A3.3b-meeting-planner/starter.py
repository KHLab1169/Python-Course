from datetime import date, datetime, time
from zoneinfo import ZoneInfo


def convert(day, at):
    """Return {zone name: local datetime} for a meeting at `at` Toronto time on `day`."""
    pass


if __name__ == "__main__":
    print(convert(date(2026, 3, 2), time(9, 0)))
