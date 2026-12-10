total = 0
while True:
    line = input("Number or done: ")
    if line == "done":
        break
    if not line.isdigit():
        continue
    total += int(line)
print(total)
