# Threaded print

Print the messages in the terminal with replies indented under their parents.

## Hints

- Read all rows once, then group them in a dictionary keyed by reply_to. Thread starters end up under the key None.
- A reply can have its own replies, so the printing function should call itself for each message's children, with one more level of indentation.
- Start the whole thing with print_thread(None, 0) and indent with "    " * depth.

## Explanation

Grouping by reply_to turns the table into a lookup: given any message id, children.get(id, []) gives its replies. The recursive function then walks the tree the same way at every level, which is why it handles replies to replies without extra code. A common mistake is running a new query for every message, which works but gets slow as the board grows.

## Checklist

- Print the messages in the terminal with replies indented under their parents
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
