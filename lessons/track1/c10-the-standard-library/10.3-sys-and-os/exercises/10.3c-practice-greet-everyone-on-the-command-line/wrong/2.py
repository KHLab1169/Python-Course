import sys
names = sys.argv[1:]
for name in names:
    print(f"Hello, {name}!")
print(f"{len(names)} people greeted")
