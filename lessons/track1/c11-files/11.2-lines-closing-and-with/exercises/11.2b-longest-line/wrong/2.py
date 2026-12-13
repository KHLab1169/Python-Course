longest = ""
with open("story.txt") as f:
    for line in f:
        line = line.rstrip("\n")
        longest = line

print(f"Longest line ({len(longest)} characters): {longest}")
