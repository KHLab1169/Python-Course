from datetime import date, datetime, timedelta

start = date(2026, 11, 20)
due = start + timedelta(days=14)
print("due:", due, due.strftime("(%A %d %B)"))
print("days until new year:", (date(2027, 1, 1) - start).days)

birthday = datetime.strptime("10/12/1815", "%d/%m/%Y").date()
age_days = (date(1852, 11, 27) - birthday).days
print("Ada Lovelace lived", age_days, "days, about", age_days // 365, "years")

meeting = datetime(2026, 11, 20, 14, 30)
print((meeting + timedelta(hours=1, minutes=45)).strftime("%H:%M"))