# Practice: Your own module

Write a module textstats.py and a main program that uses it, both in this one box.

Specification:
- Start the module with the marker line # --- textstats.py --- and the program with # --- main.py --- (the last section is the program that runs).
- textstats.py defines word_count(text), the number of words (split on whitespace), and longest_word(text), the first of the longest words ("" for empty text). Its own test code goes under if __name__ == "__main__": so it does not run on import.
- main.py imports textstats and prints word_count and longest_word for the text "the quick brown fox jumps", one per line.

Examples:
- word_count("the quick brown fox jumps") is 5
- longest_word("the quick brown fox jumps") is "quick"

Edge cases: importing textstats prints nothing; longest_word("") is "".

## Hints

- Each file starts with its marker line, exactly like # --- textstats.py ---.
- max(words, key=len) returns the first of the longest words; handle the empty list first.
- Code under if __name__ == "__main__": runs only when the file itself is run.

## Explanation

A module is just a file of definitions that other files import. The __name__ test lets the same file hold its own quick checks without them running for everyone who imports it.
