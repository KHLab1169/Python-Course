lines = ["milk\n", "eggs\n", "bread\n"]
with open("shopping.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

with open("shopping.txt", encoding="utf-8") as f:
    first = f.readline()
    rest = f.readlines()
    end = f.readline()

print(repr(first))
print(rest)
print(repr(end), "means the end of the file")
print([line.strip() for line in rest])