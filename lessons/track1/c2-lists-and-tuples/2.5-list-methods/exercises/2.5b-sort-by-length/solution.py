words = ["banana", "fig", "apple", "kiwi", "cherry"]

words.sort(key=len)                 # compare by length instead of alphabetically
print("Shortest first:", words)

words.sort(key=len, reverse=True)   # same comparison, largest first
print("Longest first:", words)