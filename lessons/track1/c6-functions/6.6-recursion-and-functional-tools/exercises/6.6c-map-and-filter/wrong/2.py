numbers = [1, 2, 3, 4, 5]
words = ['a', 'tree', 'is', 'green', 'and', 'tall']
print(list(map(lambda n: n * 2, numbers)))
print(list(filter(lambda w: len(w) >= 3, words)))
print([n * 2 for n in numbers])
print([w for w in words if len(w) >= 3])
