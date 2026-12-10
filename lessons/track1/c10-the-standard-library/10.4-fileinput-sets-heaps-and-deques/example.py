import fileinput
from pathlib import Path

# Make two small files to read (files get their own chapter next)
Path("a.txt").write_text("apple\nbanana\n")
Path("b.txt").write_text("cherry\n")

# fileinput reads the files one after the other, line by line
for line in fileinput.input(["a.txt", "b.txt"]):
    print(fileinput.filename(), fileinput.filelineno(), line.rstrip())

fruit_bowl = {"apple", "kiwi"}
print(fruit_bowl & {"apple", "banana", "cherry"})   # what both sets share