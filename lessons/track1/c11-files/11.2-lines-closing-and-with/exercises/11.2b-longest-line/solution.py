with open("story.txt", "w") as f:
    f.write("Short\nThis is the longest line here\nMedium line\n")

with open("story.txt") as f:
    lines = [line.rstrip("\n") for line in f.readlines()]

longest = max(lines, key=len)
print(f"Longest line ({len(longest)} characters): {longest}")