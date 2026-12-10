# Warm-up: Add one to a count

A warm-up for the next problem: add 1 to a count in a dictionary, even when the key isn't there yet.

The program starts with stock = {"apple": 3, "pear": 0}. It reads a fruit name, adds one of that fruit to stock, and prints the new count for that fruit.

Input: one line with a fruit name.

Output: the fruit's count after adding one.

Examples:
- input apple → output 4
- input pear → output 1

Edge cases: a fruit that isn't in stock yet, such as kiwi, starts from 0, so it prints 1.

## Hints

- stock[fruit] on its own fails with a KeyError when fruit isn't a key yet. stock.get(fruit, 0) gives 0 instead.
- Work out the new count first: stock.get(fruit, 0) + 1. For apple that is 3 + 1.
- Store it back under the same key, then print it: stock[fruit] = stock.get(fruit, 0) + 1 and print(stock[fruit]).

## Explanation

stock.get(fruit, 0) + 1 reads the count with a safe default, adds one, and the assignment stores it, creating the key if needed. That one line is the whole trick of counting with a dictionary; the next problem repeats it for four fruits.
