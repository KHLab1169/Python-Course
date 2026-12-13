with open("story.txt") as f:
    lines = f.readlines()

longest = max(lines, key=len)
print(f"Longest line ({len(longest)} characters): {longest.rstrip()}")
