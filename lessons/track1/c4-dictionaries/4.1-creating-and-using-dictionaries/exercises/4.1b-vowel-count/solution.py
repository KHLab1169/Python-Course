word = input('Type a word: ').lower()

# Each vowel is a key; the string method count gives its value
vowels = {
    'a': word.count('a'),
    'e': word.count('e'),
    'i': word.count('i'),
    'o': word.count('o'),
    'u': word.count('u'),
}
print(vowels)

# Sample run:
# Type a word: banana
# {'a': 3, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
