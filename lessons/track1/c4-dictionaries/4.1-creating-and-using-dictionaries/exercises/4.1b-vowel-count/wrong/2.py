word = input('Type a word: ').lower()
vowels = {
    'a': 'a' in word,
    'e': 'e' in word,
    'i': 'i' in word,
    'o': 'o' in word,
    'u': 'u' in word,
}
print(vowels)
