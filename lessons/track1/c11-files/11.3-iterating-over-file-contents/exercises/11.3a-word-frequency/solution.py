from collections import Counter

with open("text.txt", "w") as f:
    f.write("The cat sat. The cat ran!\nA dog saw the cat, and the dog barked.\n")

counts = Counter()
with open("text.txt") as f:
    for line in f:
        words = [word.strip(".,!?;:\"'") for word in line.lower().split()]
        counts.update(word for word in words if word)

for word, times in counts.most_common(5):
    print(f"{word:6} {times}")