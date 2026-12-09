# Examples for 2.4

## Worked example: Changing items and slices

Assigning to a position replaces one item, and del removes one. Assigning to a slice can replace a stretch with a different number of items, and the empty slice [0:0] inserts without replacing anything.

## Example 1: Editing a list in place

The list changes in place each time. Replacing one item with three makes the list longer, and assigning to the empty slice `todo[0:0]` inserts at the front.

## Example 2: Two names, one list

`b = a` gives the same list a second name, so changing an item through `b` shows up in `a`. `a[:]` makes a separate copy, so changing `c` leaves `a` alone. The last lines change a word by turning it into a list of letters.
