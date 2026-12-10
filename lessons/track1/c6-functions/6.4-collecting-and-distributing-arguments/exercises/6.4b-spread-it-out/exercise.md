# Spread it out

Store arguments for print in a list, and sep and end in a dictionary, then call print with * and **.

## Hints

- Put the values you want printed in a list, and sep and end in a dictionary.
- print(*words) is the same as passing each word as a separate argument.
- Add **settings to pass sep and end from the dictionary.

## Explanation

* spreads the list into three separate arguments, and ** turns each dictionary key into a keyword argument. print(words) without the star would print the list itself, brackets and quotes included.
