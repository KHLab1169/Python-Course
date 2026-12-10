ns = [int(x) for x in input().split()]
print([n * n for n in ns if n % 2 == 1])
