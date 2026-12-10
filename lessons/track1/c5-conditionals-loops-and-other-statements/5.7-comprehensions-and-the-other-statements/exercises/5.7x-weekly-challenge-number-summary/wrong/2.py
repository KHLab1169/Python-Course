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
    print("largest:", 0 if not numbers else sorted(numbers)[0])
    print("even:", [n for n in numbers if n % 2 == 0])
