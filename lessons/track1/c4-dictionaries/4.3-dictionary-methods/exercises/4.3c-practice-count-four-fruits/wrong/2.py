c = {}
for _ in range(4):
    f = input()
    c[f] = c.get(f, 1) + 1
print(c)
