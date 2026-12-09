# Fix the list

Start with ['apple', 'banana', 'cherry', 'date']. Replace banana with blueberry, delete date, and insert 'apricot' at the front using slice assignment.

## Hints

- Banana is at position 1, so fruits[1] = ... replaces it.
- del fruits[-1] removes the last item.
- Assigning a list to the empty slice fruits[0:0] inserts at the front without removing anything.

## Explanation

Lists can be changed after you create them, unlike strings. The empty slice [0:0] is a spot before the first item, so assigning to it inserts. A common mistake is fruits[0] = "apricot", which replaces apple instead of inserting before it.
