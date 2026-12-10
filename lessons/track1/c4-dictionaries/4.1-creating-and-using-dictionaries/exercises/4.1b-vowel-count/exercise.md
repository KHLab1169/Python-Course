# Vowel count

Read a word and print a dictionary of how many times each vowel appears in it: {'a': ..., 'e': ..., 'i': ..., 'o': ..., 'u': ...}. Use the string method count and treat capitals like small letters.

## Hints

- Make the word lower case first, so 'A' and 'a' count as the same letter.
- word.count('a') gives how many times 'a' appears in the word.
- Build the dictionary with one key per vowel: {'a': word.count('a'), 'e': ..., ...} and print it.

## Explanation

The keys are the vowels and the values are their counts, so one print shows them all. The dictionary keeps the order the keys were written in. Lesson 4.3 and chapter 5 show how to count every letter, whatever the word.
