# Make a sample file to work on
with open("story.txt", "w") as f:
    f.write("Once upon a time\nthere was a snake\nthat learned to code.\n")

with open("story.txt") as source, open("story_numbered.txt", "w") as target:
    for number, line in enumerate(source, start=1):
        target.write(f"{number:3}: {line}")      # the line keeps its own \n

with open("story_numbered.txt") as f:
    print(f.read(), end="")