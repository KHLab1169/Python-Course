from datetime import date

# Rule: a reading streak is the number of consecutive days, ending today
# or yesterday, on which at least one page was logged.


def streak(days_read: set[date], today: date) -> int:
    day = today if today in days_read else date.fromordinal(today.toordinal() - 1)
    count = 0
    while day in days_read:
        count += 1
        day = date.fromordinal(day.toordinal() - 1)
    return count


d = date(2026, 10, 31)
log = {date(2026, 10, 28), date(2026, 10, 29), date(2026, 10, 30)}
print(streak(log, d))                      # nothing today yet, streak still counts
print(streak(log | {d}, d))                # read today too
print(streak({date(2026, 10, 20)}, d))     # long gap
