def word_report(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return "\n".join(f"{word}: {n}" for word, n in sorted(counts.items()))
