with open("notes.txt", "w") as f:
    f.write("Buy milk\nLearn Python files\nCall Grace\nPython generators next\n")

word = input("Search for: ").lower()
found = 0

with open("notes.txt") as f:
    for number, line in enumerate(f, start=1):   # reads one line at a time
        if word in line.lower():
            print(f"{number}: {line.rstrip()}")
            found += 1

if found == 0:
    print("No lines contain", repr(word))

# Sample run:
# Search for: python
# 2: Learn Python files
# 4: Python generators next