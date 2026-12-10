readings = [12, 15, -1, 14, 999, 13]

for r in readings:
    if r < 0:
        continue          # a sensor glitch: skip it
    if r > 100:
        print("Alarm at reading", r)
        break             # stop checking
    print("ok", r)
else:
    print("All readings checked, no alarm")

for n in [9, 15, 21]:
    if n % 2 == 0:
        print("found an even number:", n)
        break
else:
    print("no even numbers")