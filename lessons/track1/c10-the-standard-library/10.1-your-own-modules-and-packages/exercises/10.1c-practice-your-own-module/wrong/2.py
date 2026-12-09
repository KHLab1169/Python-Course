# --- textstats.py ---
def word_count(text):
    return len(text.split(" "))
def longest_word(text):
    return max(text.split(), key=len)

# --- main.py ---
import textstats
text = "the quick brown fox jumps"
print(textstats.word_count(text))
print(textstats.longest_word(text))
