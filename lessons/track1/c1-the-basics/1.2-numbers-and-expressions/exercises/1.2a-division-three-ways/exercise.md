# Division three ways

For 17 and 5, show the results of /, // and %. Then check that (17 // 5) * 5 + 17 % 5 gives back 17 and explain why.

## Hints

- Print 17 / 5, then 17 // 5, then 17 % 5, each in its own print().
- // tells you how many whole times 5 fits into 17; % tells you what is left over.
- Whole times multiplied by 5, plus the leftover, has to give back what you started with.

## Explanation

17 // 5 is 3 because 5 fits into 17 three whole times, and 17 % 5 is 2 because that leaves 2 over. Three fives (15) plus the 2 left over gives 17 again, which is the rule that ties // and % together. A common slip is to expect 17 / 5 to give 3; in Python 3, / always gives the exact result as a float.
