# --- textstats.py ---
"""Small text statistics."""


def word_count(text):
    return len(text.split())


def longest_word(text):
    words = text.split()
    return max(words, key=len) if words else ""


if __name__ == "__main__":
    print(word_count("one two"), longest_word("one three"))

# --- main.py ---
import textstats

text = "the quick brown fox jumps"
print(textstats.word_count(text))
print(textstats.longest_word(text))
