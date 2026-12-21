# A check that catches bad sorts

Write check_sort(sort). It tests a sorting function: it calls sort(xs) on many generated lists of integers and raises AssertionError (with a helpful message) as soon as a result is wrong. For a correct sort, such as sorted, it returns without raising.

Your check will be run against sorted and against six broken sorts, each wrong in a different way: some only on certain lists. Catch them all. Use random.Random with a fixed seed, so your check gives the same result every time.

## Hints

- Two properties together describe a sort: the result is in ascending order, and it has exactly the same items as the input, the same number of times (collections.Counter compares that).
- Think about which lists reveal which bugs: duplicates, negative numbers, empty lists, and lists longer than ten items.
- Generate lengths from 0 to about 15 and values from a small range around zero, like -20 to 20, so repeats and negatives turn up often. Pass sort a copy, and compare with your own copy of the input.

## Explanation

Each property alone lets bugs through: dropping duplicates keeps the order, and descending order keeps the items. Together they say exactly what sorting means. The generator matters as much: a small value range gives repeats, a range around zero gives negatives, lengths from 0 include the empty list, and lengths past ten reach the bugs that only show on longer lists.
