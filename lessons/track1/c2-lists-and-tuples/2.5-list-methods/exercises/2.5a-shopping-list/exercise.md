# Shopping list

Build a shopping list with append and insert, remove one item, pop the last one and print what was popped, then sort the rest.

## Hints

- Start with an empty list, shopping = [], and add items with append.
- insert(0, item) puts an item at the front.
- pop() removes and returns the last item, so store its result in a variable before printing it.

## Explanation

append, insert, remove and sort change the list and return None, while pop also hands back what it removed. Writing shopping = shopping.sort() is a classic trap: sort returns None, so you lose your list.
