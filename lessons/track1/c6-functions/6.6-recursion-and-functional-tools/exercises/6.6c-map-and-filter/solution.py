numbers = [1, 2, 3, 4, 5]
words = ['a', 'tree', 'is', 'green', 'and', 'tall']

doubled = list(map(lambda n: n * 2, numbers))
long_words = list(filter(lambda w: len(w) > 3, words))
print(doubled)
print(long_words)

# The same results with comprehensions, which most Python programmers prefer
print([n * 2 for n in numbers])
print([w for w in words if len(w) > 3])