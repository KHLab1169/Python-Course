with open("source.txt", "w", encoding="utf-8") as f:
    f.write("alpha\nbeta\ngamma\n")

with open("source.txt", encoding="utf-8") as src, open("upper.txt", "w", encoding="utf-8") as dst:
    for line in src:
        dst.write(line.upper())
with open("upper.txt", encoding="utf-8") as f:
    print(f.read().split())

try:
    with open("source.txt", encoding="utf-8") as f:
        print("inside the block, closed?", f.closed)
        raise ValueError("something broke halfway")
except ValueError as error:
    print("ValueError caught:", error)
print("after the block, closed?", f.closed)