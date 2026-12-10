# Examples for 16.2

## Worked example: A first unittest test case

Every method whose name starts with test_ is one test. unittest runs them all and reports each one; the time on the last lines varies from run to run.

## Example 1: Testing a class with setUp and assertRaises

Every test starts from a fresh account with 100, so the deposit in one test cannot change the numbers in another. `assertRaises` checks that the error happens, and the overdraw test also checks the balance was left alone. `argv` and `exit=False` only let the example run inside this page.

## Example 2: Reading a failure, and the pytest style

The failure report names the test, shows the assertion and the AssertionError with the two values (6 != 3), which points straight at the bug: `split(" ")` creates empty strings for each extra space, while plain `split()` would not. The pytest version needs no class, just functions with `assert`.
