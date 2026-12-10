scores = []
while True:
    line = input()
    if not line:
        break
    scores.append(int(line))
passed = [s for s in scores if s >= 50]
if not passed:
    print("none passed")
else:
    print("passed:", passed)
    print("count:", len(passed))
