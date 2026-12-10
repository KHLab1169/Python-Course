sentence = 'Python makes simple things simple'

# Each word becomes a key, and its length becomes the value
lengths = {word: len(word) for word in sentence.split()}
print(lengths)