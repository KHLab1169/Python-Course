# Practice: Swap the ends

Write a program that reads four lines into a list, swaps the first and last items by assigning to their indices, and prints the list.

Input: four lines of text.

Output: the changed list, printed with print(items).

Examples:
- a, b, c, d print ['d', 'b', 'c', 'a']
- tea, cake, soup, jam print ['jam', 'cake', 'soup', 'tea']

Edge cases: identical first and last items stay the same.

## Hints

- Build the list with four input() calls inside square brackets.
- Save the first item in a variable before overwriting it.
- Then assign items[0] and items[-1].

## Explanation

Lists can be changed in place by index. Without the temporary variable, the first assignment overwrites the value you still need, and both ends end up the same.
