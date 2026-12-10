# Examples for 2.5

## Worked example: The list methods

Most list methods change the list itself and return None, which is why result is None. pop is the exception: it removes an item and gives it back. sorted() leaves the original alone and returns a new sorted list.

## Example 1: A queue at the counter

`pop(0)` takes the first person out and gives them back, so it can be stored. `remove` deletes by value, `index` finds a position and `count` counts matches. For long queues, `collections.deque` is faster, as you will see later.

## Example 2: Sorting in place, sorting a copy, sorting by a key

Plain sorting puts capital letters before lower case, so "Fig" comes first. `key=str.lower` compares the lower-case versions instead. `words.sort()` changed `words` itself and returned `None`, which is what `result` holds.
