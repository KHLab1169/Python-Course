# Examples for 3.1

## Worked example: Strings behave like sequences

Everything you learned about sequences works on strings. The one difference from lists is that strings cannot be changed in place, so s[0] = "B" fails. To get a changed string you build a new one.

## Example 1: Text problems as sequence problems

`index` finds the position of the @ so slices can cut out the user name and the domain. `count` counts characters, and `in` plus a slice make a rough check. The last lines take the first letter of each word.

## Example 2: Strings never change, results are new strings

`capitalize()` gave back a new string and left `name` alone until the result was assigned to it. Assigning to a position raises a TypeError. Capital letters sort before lower case, so "Zebra" counts as smaller.
