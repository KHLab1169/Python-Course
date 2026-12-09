# Examples for A1.6

## Worked example: get, setdefault and set algebra

get() reads with a default instead of raising KeyError. setdefault() inserts a starting value only when the key is missing and returns whatever is stored.

## Example 1: Grouping, merging and key rules

`setdefault` created each person's list the first time and appended afterwards. `|` built a merged dictionary without touching `defaults`. Because `1 == True == 1.0` and their hashes match, the three assignments wrote to one key, which keeps the first key object and the last value.

## Example 2: Set algebra and live views

Sets answer "who is in both?", "who is in either?", "who is only in python?" in one operator each (sorted here because sets have no order). The `items` view was taken before "cake" was added and still shows it, because views are live. `dict.fromkeys` removes duplicates while keeping first-seen order.
