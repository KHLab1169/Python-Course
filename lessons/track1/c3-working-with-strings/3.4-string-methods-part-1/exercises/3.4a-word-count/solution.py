sentence = input("Type a sentence: ")

words = sentence.split()          # split on spaces into a list of words
print("Words:", len(words))       # the length of the list is the word count
print("-".join(words))            # glue the words back together with hyphens

# Sample run:
# Type a sentence: Python is fun to learn
# Words: 5
# Python-is-fun-to-learn