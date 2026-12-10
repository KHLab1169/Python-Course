import string


def top_words(text, n=5):
    counts = {}
    for word in text.lower().split():
        word = word.strip(string.punctuation)
        if word:
            counts[word] = counts.get(word, 0) + 1
    ranked = sorted(counts, key=counts.get, reverse=True)
    result = []
    for word in ranked[:n]:
        result.append((word, counts[word]))
    return result


ZEN = """Beautiful is better than ugly. Explicit is better than implicit.
Simple is better than complex. Complex is better than complicated.
Flat is better than nested. Sparse is better than dense. Readability counts."""

if __name__ == "__main__":
    for word, count in top_words(ZEN):
        print(f"{word:<8}{count}")
    assert top_words(ZEN)[0] == ("is", 6)