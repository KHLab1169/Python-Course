# Examples for 4.1

## Worked example: Looking things up by name

Square brackets with a key give you its value, and assigning to a new key adds it. The in operator checks keys, not values. Keys must be values that cannot change, such as strings, numbers or tuples; a list cannot be a key.

## Example 1: A phone book

Adding Cy and changing Ben use the same syntax. `in` checks keys only, so the phone number is not found. Looking up a deleted key raises a KeyError, which the next lesson shows how to avoid with `get`.

## Example 2: Counting with a dictionary

For each word, `counts.get(w, 0)` gives the count so far (0 the first time) and one is added. `max(counts, key=counts.get)` finds the key with the highest value. The last line uses tuples as keys, which works because tuples cannot change.
