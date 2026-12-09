text = """The cat sat on the mat. The dog sat on the log.
The cat saw the dog, and the dog saw the cat!"""

counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(sorted(counts.items(), key=lambda kv: -kv[1])[:5])