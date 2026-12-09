from decimal import Decimal

def minutes(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)

def overlaps(a, b):
    return a["day"] == b["day"] and minutes(a["start"]) < minutes(b["end"]) and minutes(b["start"]) < minutes(a["end"])

def split_tips(total, hours):
    cents = int(Decimal(total) * 100)
    all_hours = sum(hours.values())
    shares = {p: int(Decimal(cents) * h / all_hours) for p, h in hours.items()}
    leftover = cents - sum(shares.values())
    for p in sorted(hours, key=lambda p: (-hours[p], p))[:leftover]:
        shares[p] += 1
    return {p: (Decimal(c) / 100).quantize(Decimal("0.01")) for p, c in shares.items()}

base = {"day": "Fri", "start": "09:00", "end": "17:00"}
for start, end, label in [("17:00", "22:00", "back-to-back"), ("16:59", "22:00", "one minute overlap"), ("06:00", "09:00", "ends as it starts")]:
    print(f"{label:20} overlaps: {overlaps(base, {'day': 'Fri', 'start': start, 'end': end})}")

for total, hours in [("100.00", {"ana": 3, "ben": 3, "cy": 3}), ("0.01", {"ana": 4, "ben": 2, "cy": 2}), ("57.35", {"ana": 7.5, "ben": 4, "cy": 1})]:
    shares = split_tips(total, {k: Decimal(str(v)) for k, v in hours.items()})
    print(total, {p: str(s) for p, s in shares.items()}, "sums exactly:", sum(shares.values()) == Decimal(total))