# Practice: Count four fruits

Write a program that reads four fruit names and counts them in a dictionary using get, then prints the dictionary.

Input: four lines, each a fruit name.

Output: the dictionary, with keys in the order they first appeared.

Examples:
- apple, pear, apple, fig print {'apple': 2, 'pear': 1, 'fig': 1}

Edge cases: four identical names print {'kiwi': 4}.

## Hints

- Start with an empty dictionary.
- counts.get(fruit, 0) is the count so far, or 0 the first time.
- You can repeat the same two lines four times, or use a loop if you already know one.

## Explanation

get with a default of 0 makes the first count and every later count the same line of code. Dictionaries keep insertion order, so the printed keys follow the order the fruits were typed. Repeating the two lines four times is fine here; loops in chapter 5 make it shorter.
