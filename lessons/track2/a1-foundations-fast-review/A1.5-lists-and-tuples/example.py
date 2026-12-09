a = [1, 2, 3]
b = a          # a second name for the same list
c = a[:]       # a shallow copy
b.append(4)
print(a, b, c)
print(a is b, a is c, a == c)

point = (3, 4)
x, y = point
first, *rest = [10, 20, 30, 40]
print(x, y, first, rest)

grid = [[0] * 3] * 2   # trap: both rows are the same list
grid[0][0] = 1
print(grid)