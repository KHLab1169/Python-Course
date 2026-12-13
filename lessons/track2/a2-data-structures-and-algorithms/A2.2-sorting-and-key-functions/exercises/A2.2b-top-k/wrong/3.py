import heapq


def unique_words(text):
    return list(dict.fromkeys(text.split()))


def longest_heap(text, k=3):
    return heapq.nlargest(k, unique_words(text), key=len)


def longest_sorted(text, k=3):
    return sorted(unique_words(text), key=len, reverse=True)[:k]


TEXT = """Namespaces are one honking great idea -- let's do more of those!
Although practicality beats purity. Errors should never pass silently,
unless explicitly silenced."""

if __name__ == "__main__":
    print(longest_heap(TEXT))
