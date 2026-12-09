# First and rest

From a list of scores, unpack the first score, the last score and everything in the middle using a starred name.

## Hints

- Unpacking can take a name with a star in front, which collects whatever is left over.
- Put a plain name first, a starred name in the middle and a plain name last.
- first, *middle, last = scores

## Explanation

The plain names take one value each from the ends, and the starred name gets a list of the rest. Only one name may have a star. With a two-item list, middle would simply be an empty list.
