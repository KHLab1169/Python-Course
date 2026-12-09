# Tests that catch bugs

The module shipping provides shipping_cost(weight_kg, express=False), which returns a price in cents. Write pytest-style test functions (names starting with test_) that pass on the correct code and catch the bugs hidden in five broken versions.

Specification of shipping_cost:
- A weight must be more than 0 and at most 30 kg; anything else raises ValueError.
- Up to and including 1 kg costs 500.
- Every started kilogram above 1 kg adds 200 (1.2 kg costs 700, 2 kg costs 700, 2.01 kg costs 900).
- express=True doubles the total.

Grading: your tests run against the correct function, where every test must pass, then against five versions that each break one rule, where at least one test must fail. Write at least four tests.

Edge cases to think about: the exact limits 0 and 30, just past them, partial kilograms, and express on a parcel heavier than 1 kg. Use pytest.raises(ValueError) for the errors (a small stand-in for pytest is available here).

## Hints

- Test the exact boundaries: 1 kg costs 500, 30 kg is accepted, 0 and just over 30 raise ValueError.
- Partial kilograms round up: test 1.2 kg and a value just over a whole kilogram like 2.01.
- Express must double the price; with 1 kg doubling and adding 500 give the same answer, so test express on a heavier parcel.

## Explanation

Each broken version breaks one rule at a boundary or in a specific case, which is exactly where good tests look. The express mutant is the instructive one: a test with a 1 kg parcel cannot tell doubling from adding 500, so you need a case where the two differ. This way of checking tests against deliberate bugs is mutation testing, and it is a strong answer to "how do you know your tests are good?".
