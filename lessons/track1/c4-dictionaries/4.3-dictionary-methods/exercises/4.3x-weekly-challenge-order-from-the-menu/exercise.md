# Weekly challenge: Order from the menu

This challenge mixes chapter 4: dictionaries, get() with a default, and formatting with a dictionary.

The starter defines a menu of prices. Write the rest of a program that reads an item and a quantity, then prints the order line.

Specification:
- Ignore spaces around the item and its case.
- An item that is not on the menu costs 0.
- Print the line with this template and format_map(): "{qty} x {item} = {total:.2f}"

Input: two lines, the item and the quantity (a whole number).

Output: one line, for example 3 x tea = 7.50

Examples:
- " Tea" and 3 print 3 x tea = 7.50
- "cake" and 2 print 2 x cake = 8.00

Edge cases: "pizza" and 1 print 1 x pizza = 0.00.

## Hints

- Clean the item with strip() and lower() so " Tea" finds "tea".
- menu.get(item, 0) returns 0 instead of raising KeyError.
- Put qty, item and total in a dictionary, then call format_map on the template.

## Explanation

get() with a default is the dictionary's built-in answer to missing keys: menu[item] would stop the program with KeyError for pizza. format_map fills the template's names straight from the dictionary.
