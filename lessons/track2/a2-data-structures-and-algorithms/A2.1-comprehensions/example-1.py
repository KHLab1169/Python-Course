nums = [4, -2, 7, 0, -5, 9]
print([n for n in nums if n > 0])
print([n if n > 0 else 0 for n in nums])

prices = {"tea": 2.5, "cake": 4.0, "scone": 3.25}
print({item: round(p * 1.15, 2) for item, p in prices.items()})
print({p: item for item, p in prices.items() if p > 3})

grid = [[1, 2, 3], [4, 5, 6]]
print([x for row in grid for x in row], [[row[i] for row in grid] for i in range(3)])