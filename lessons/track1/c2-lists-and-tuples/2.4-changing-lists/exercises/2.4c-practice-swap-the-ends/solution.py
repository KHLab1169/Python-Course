items = [input(), input(), input(), input()]
first = items[0]
items[0] = items[-1]
items[-1] = first
print(items)
