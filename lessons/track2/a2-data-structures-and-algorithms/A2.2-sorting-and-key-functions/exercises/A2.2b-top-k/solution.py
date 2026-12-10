import heapq
import string


def unique_words(text):
    words = [w.strip(string.punctuation) for w in text.split()]
    return list(dict.fromkeys(w for w in words if w))


def longest_heap(text, k=3):
    return heapq.nlargest(k, unique_words(text), key=len)


def longest_sorted(text, k=3):
    return sorted(unique_words(text), key=len, reverse=True)[:k]


TEXT = """Namespaces are one honking great idea -- let's do more of those!
Although practicality beats purity. Errors should never pass silently,
unless explicitly silenced."""

if __name__ == "__main__":
    print(longest_heap(TEXT))
    assert longest_heap(TEXT) == longest_sorted(TEXT)