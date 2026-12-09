numbers = []
while True:
    line = input()
    if line == "":
        break
    numbers.append(int(line))
print("count:", len(numbers))
print("total:", sum(numbers))
print("largest:", max(numbers) if numbers else 0)
print("even:", [n for n in numbers if n % 2 == 0])
