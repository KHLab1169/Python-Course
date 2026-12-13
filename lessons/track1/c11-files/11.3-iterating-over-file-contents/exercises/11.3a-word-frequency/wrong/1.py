from collections import Counter

counts = Counter()
with open("text.txt") as f:
    for line in f:
        words = [word.strip(".,!?;:\"'") for word in line.split()]
        counts.update(word for word in words if word)

for word, times in counts.most_common(5):
    print(f"{word:6} {times}")
