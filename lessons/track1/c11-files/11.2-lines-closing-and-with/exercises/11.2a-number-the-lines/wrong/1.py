with open("story.txt") as source, open("story_numbered.txt", "w") as target:
    for number, line in enumerate(source):
        target.write(f"{number:3}: {line}")

with open("story_numbered.txt") as f:
    print(f.read(), end="")
