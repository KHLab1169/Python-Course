lines = ["red\n", "green\n", "blue\n"]

with open("colours.txt", "w") as f:
    f.writelines(lines)              # writes each string exactly as given

with open("colours.txt") as f:
    print(repr(f.readline()))        # one line, newline included
    print(f.readlines())             # the remaining lines, as a list

print("Closed:", f.closed)           # with closed the file for us