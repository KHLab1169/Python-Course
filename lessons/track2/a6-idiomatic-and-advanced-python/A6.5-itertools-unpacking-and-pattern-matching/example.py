from itertools import chain, product

first, *middle, last = [10, 20, 30, 40, 50]
print(first, middle, last)

head, *_ = "python".partition("t")
print(head)

print(list(chain([1, 2], (3, 4), range(5, 7))))
print(list(product("ab", [1, 2])))

# The walrus operator assigns inside an expression.
data = [3, 8, 1, 9, 4]
if (n := len(data)) > 3:
    print(f"{n} items, more than 3")

for x, (y, z) in [(1, (2, 3)), (4, (5, 6))]:
    print(x + y + z, end=" ")
print()
