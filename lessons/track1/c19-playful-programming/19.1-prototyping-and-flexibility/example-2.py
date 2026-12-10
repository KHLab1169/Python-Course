import string
from collections import Counter

STOP_WORDS = {"the", "on", "and", "a"}

def words(text):
    """Lower-case words with punctuation removed."""
    cleaned = text.lower().translate(str.maketrans("", "", string.punctuation))
    return cleaned.split()

def top_words(text, n=3, skip=STOP_WORDS):
    return Counter(w for w in words(text) if w not in skip).most_common(n)

text = """The cat sat on the mat. The dog sat on the log.
The cat saw the dog, and the dog saw the cat!"""

print(top_words(text))
print(top_words(text, n=2, skip=set()))
assert words("Hi, there!") == ["hi", "there"]