scores = []
while True:
    line = input()
    if line == "":
        break
    scores.append(int(line))
passed = []
for s in scores:
    if s >= 50:
        passed.append(s)
count = 0
for s in passed:
    count = count + 1
if len(passed) == 0:
    print("none passed")
else:
    print("passed:", passed)
    print("count:", count)
