# 1. Aliasing
a = [1, 2]
b = a
b += [3]
print(1, a)                      # [1, 2, 3]  += on a list mutates in place

# 2. Same code with a tuple
t = (1, 2)
u = t
u += (3,)
print(2, t)                      # (1, 2)  tuples are immutable, u is rebound

# 3. Mutable default argument
def add(x, bucket=None):
    bucket = [*(bucket or []), x]
    return bucket
add(1)
print(3, add(2))                 # [1, 2]  the default list is shared

# 4. is versus ==
print(4, [1] == [1], [1] is [1]) # True False

# 5. None checks
x = None
print(5, x is None)              # True  use is for None

# 6. Late-binding closures
funcs = [lambda: i for i in range(3)]
print(6, [f() for f in funcs])   # [2, 2, 2]

# 7. The fix: bind the value as a default
funcs = [lambda i=i: i for i in range(3)]
print(7, [f() for f in funcs])   # [0, 1, 2]

# 8. List multiplication copies references
grid = [[0] * 2] * 2
grid[0][0] = 9
print(8, grid)                   # [[9, 0], [9, 0]]

# 9. Strings are immutable
s = "hi"
s2 = s
s += "!"
print(9, s2)                     # hi

# 10. Dict views are live
d = {"a": 1}
keys = d.keys()
d["b"] = 2
print(10, list(keys))            # ['a', 'b']
