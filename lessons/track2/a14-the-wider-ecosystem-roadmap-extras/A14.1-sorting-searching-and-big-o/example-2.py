import bisect

shifts = [("Ada", "Mon", 6), ("Grace", "Tue", 8), ("Linus", "Mon", 8), ("Ada", "Tue", 4), ("Grace", "Mon", 6)]
by_name = sorted(shifts, key=lambda s: s[0])          # secondary key first
by_day_then_name = sorted(by_name, key=lambda s: s[1]) # primary key second: ties keep name order
for s in by_day_then_name:
    print(s)

cut_offs = [0, 500, 1_000, 5_000]      # sorted thresholds in cents
labels = ["small", "medium", "large", "huge"]
for amount in (250, 500, 4_999, 12_000):
    print(amount, labels[bisect.bisect_right(cut_offs, amount) - 1])