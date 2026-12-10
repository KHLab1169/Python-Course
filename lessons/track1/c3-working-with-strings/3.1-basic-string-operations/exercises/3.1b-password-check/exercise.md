# Password check

Ask for a password and say whether it contains the digit 7 and whether it is at least 8 characters long.

## Hints

- "7" in password checks whether the character 7 appears anywhere in the text.
- len(password) gives the number of characters.
- len(password) >= 8 answers True or False. Comparisons like >= are covered in chapter 5.

## Explanation

input() always gives text, so you look for the character "7", not the number 7. Writing 7 in password without quotes raises a TypeError, because you cannot search text for a number.
