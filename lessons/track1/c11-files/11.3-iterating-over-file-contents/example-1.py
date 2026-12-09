from collections import Counter
import string

with open("poem.txt", "w", encoding="utf-8") as f:
    f.write("The rain in Spain\nfalls mainly on the plain.\n\nThe rain, the rain!\n")

counts = Counter()
with open("poem.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        if not line.strip():
            print(f"line {number} is blank")
            continue
        words = line.lower().translate(str.maketrans("", "", string.punctuation)).split()
        counts.update(words)

print(counts.most_common(3))