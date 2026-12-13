with open("story.txt") as source:
    for number, line in enumerate(source, start=1):
        print(f"{number:3}: {line}", end="")
