numbers = []
while True:
    line = input()
    if line == "":
        break
    numbers.append(int(line))
if not numbers:
    print("no numbers")
else:
    print("count:", len(numbers))
    print("total:", sum(numbers))
    print("largest:", max(numbers))
    print("even:", [n for n in numbers if n % 2 == 0])
