# Counting list

Subclass list to make a list that counts how many times items have been read by index.

## Hints

- class CounterList(list): inherits everything a list can do.
- Override __getitem__: add 1 to a counter, then return super().__getitem__(index).
- Set the counter to 0 in __init__, and remember to pass the arguments on with super().__init__(*args).

## Explanation

Subclassing list gives you append, sort, len and everything else for free; you only change the one behaviour you care about. super().__getitem__ hands the real work back to list. Note that a for loop over the list does not go through __getitem__ (list has its own faster way to loop), so loops are not counted.
