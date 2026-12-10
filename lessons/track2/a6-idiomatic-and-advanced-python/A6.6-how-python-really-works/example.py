a = [1, 2, 3]
b = a          # no copy: b is a second name for the same list
b.append(4)
print(a, a is b)

c = a[:]       # a new list with the same items
c.append(5)
print(a, c, a is c)

x = 256
y = 256
print(x == y, id(x) == id(y))  # small ints are cached; do not rely on it

def add_one(items):
    items.append(1)   # mutates the caller's object
    items = [99]      # rebinds the local name only
    return items

nums = []
print(add_one(nums), nums)
