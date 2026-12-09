# Prototype: which words appear most often?
text = "the cat sat on the mat and the dog sat too"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:3])
