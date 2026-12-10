# Practice: Write the unit tests

This time the function is written for you and the tests are your job. shipping_cost(weight_kg, express=False) is already in the starter code; do not change it. Below it, write class TestShippingCost(unittest.TestCase).

The function's rules:
- Up to and including 1 kg costs 500 cents.
- Every started kilogram above 1 kg adds 200 cents (1.2 kg costs 700, 2 kg costs 700, 2.01 kg costs 900).
- express=True doubles the price.
- A weight of 0 or less raises ValueError.

Your tests pass if they all pass on the real function, and if they catch four buggy versions of it, one per rule (the grader swaps them in). Write at least four test methods; use assertEqual and assertRaises.

## Hints

- Each rule needs at least one test, and the edges matter most: exactly 1 kg, just above 1 kg (such as 1.2), a whole number of kilograms (2), and just above it (2.01).
- For express, check a weight where doubling and adding a fixed amount give different answers, for example 3 kg: 900 doubled is 1800.
- with self.assertRaises(ValueError): shipping_cost(0) checks the error.

## Explanation

This is how the grader of this course judges tests, and how mutation testing tools such as mutmut judge them: good tests fail when the code is wrong. A test suite can pass and still be weak: four tests that check 0.5, 2 and 3 kg and one express parcel all pass, yet miss three of the four bugs because they never check exactly 1 kg, a fractional kilogram or a bad weight. Boundary values (exactly at a limit, just above it) catch most real bugs, because that is where < and <= differ.
