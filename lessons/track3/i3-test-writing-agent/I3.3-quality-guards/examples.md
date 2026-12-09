# Examples for I3.3

## Worked example: Finding the assertions in a test file with ast

ast reads code without running it, so you can judge a generated test before it ever executes. test_runs passes but checks nothing, and test_always can never fail: both add coverage without catching bugs.

## Example 1: Rejecting useless tests with ast

`ast` reads the tests without running them. A test with no assertion, or only `assert True`, is rejected even though it would raise coverage; so is one that sleeps. A `pytest.raises` block counts as an assertion. Only two of the five tests are worth keeping.

## Example 2: Mutation testing: do the tests notice a bug?

Each mutant is the original code with one small bug. The weak suite passes against the `>` mutant and the 50→51 mutant: it never tests the boundary of 50, so those bugs would go unnoticed despite full line coverage. Adding boundary tests at 50 and 49 kills every mutant.
