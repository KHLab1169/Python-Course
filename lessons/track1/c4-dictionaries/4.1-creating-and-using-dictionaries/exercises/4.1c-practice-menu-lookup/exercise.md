# Practice: Menu lookup

The menu is {"tea": 2.5, "coffee": 3.0, "cake": 4.25}. Write a program that reads an item and prints its price, or not on the menu if it is missing, using the get method.

Input: one line with an item name.

Output: the price, or the text not on the menu.

Examples:
- input tea → output 2.5
- input cake → output 4.25
- input soup → output not on the menu

Edge cases: names are matched exactly, so Tea is not on the menu.

## Hints

- Copy the menu dictionary into your program.
- menu.get(item, default) returns the default when the key is missing.
- Indexing with menu[item] would crash with a KeyError for soup.

## Explanation

get() handles a missing key without an error, and its second argument chooses what to return instead of None. It is the everyday way to look something up when it might not be there.
