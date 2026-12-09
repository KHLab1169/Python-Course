with open("poem.txt", "w") as f:
    f.write("Roses are red\nViolets are blue\n")

with open("poem.txt") as f:            # one character at a time
    count = 0
    while True:
        char = f.read(1)
        if not char:                   # an empty string means the end
            break
        count += 1
print("Characters:", count)

with open("poem.txt") as f:            # everything at once
    print(f.read().splitlines())

with open("poem.txt") as f:            # lazily: the file is an iterator
    for number, line in enumerate(f, start=1):
        print(number, line.rstrip())