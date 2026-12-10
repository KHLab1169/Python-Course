numbers = [int(x) for x in input("Numbers: ").split()]
print([n * n for n in numbers if n % 2 == 0])
