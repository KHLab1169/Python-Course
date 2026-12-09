from datetime import datetime, timezone, timedelta


def is_overdue(due_date, now=None):
    now = now or datetime.now(timezone.utc)
    return now.date() > due_date


due = datetime(2026, 11, 20, tzinfo=timezone.utc).date()
evening_toronto = datetime(2026, 11, 20, 21, 30, tzinfo=timezone(timedelta(hours=-5)))
print("21:30 in Toronto, compared in local time:", evening_toronto.date() > due)
print("same moment in UTC:", is_overdue(due, now=evening_toronto.astimezone(timezone.utc)))
print("test with a fixed clock, next day:", is_overdue(due, now=datetime(2026, 11, 21, 12, tzinfo=timezone.utc)))