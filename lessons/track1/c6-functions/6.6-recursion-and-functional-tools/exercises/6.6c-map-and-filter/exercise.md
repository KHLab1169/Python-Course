# map and filter

Use map with a lambda to double a list of numbers, and filter to keep only the words longer than 3 letters. Then write both as comprehensions.

## Hints

- map(function, list) applies the function to each item. lambda n: n * 2 is a small function that doubles its argument.
- filter(function, list) keeps the items for which the function returns true, such as lambda w: len(w) > 3.
- map and filter give back iterators, so wrap them in list() to see the results. The comprehension versions are [n * 2 for n in numbers] and [w for w in words if len(w) > 3].

## Explanation

map and filter return iterators that produce values only when asked, which is why list() is needed to see them. Comprehensions do the same job and are usually easier to read, so prefer them unless you already have a named function to pass to map.
