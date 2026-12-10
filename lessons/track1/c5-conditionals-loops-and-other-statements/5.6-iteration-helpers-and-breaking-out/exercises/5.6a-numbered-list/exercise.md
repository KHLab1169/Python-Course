# Numbered list

Print a shopping list numbered from 1 using enumerate, and print two lists side by side with zip.

## Hints

- enumerate(items, start=1) gives you a number and an item each time round the loop.
- zip(list1, list2) gives you one item from each list at a time.
- Loop with for number, item in enumerate(shopping, start=1): and for item, price in zip(shopping, prices):.

## Explanation

enumerate saves you from keeping your own counter variable. zip pairs items by position, so the lists must be in the same order. If one list is longer, zip silently ignores the extra items.
