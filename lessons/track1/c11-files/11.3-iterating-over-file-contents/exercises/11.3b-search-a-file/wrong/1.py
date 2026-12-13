word = input("Search for: ").lower()
found = 0

with open("notes.txt") as f:
    for number, line in enumerate(f, start=1):
        if word in line:
            print(f"{number}: {line.rstrip()}")
            found += 1

if found == 0:
    print("No lines contain", repr(word))
