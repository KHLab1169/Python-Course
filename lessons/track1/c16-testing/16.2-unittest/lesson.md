# unittest

Test cases, assertion methods, setUp, and running the tests.

## Idea

doctest is great for small examples, but larger programs need tests that are organised, can set up data, and report clearly. **unittest** is Python's built-in testing framework. You write a class that inherits from `unittest.TestCase`, and each method whose name starts with `test` is one test. Inside, **assertion methods** check results: `assertEqual(a, b)`, `assertTrue(x)`, `assertIn(item, container)`, `assertRaises(Error)` and more. When an assertion fails, unittest tells you which test, which line and what the two values were.

Tests often need the same starting point: an account with 100 in it, a temporary file, a small database. **setUp** runs before every test method and builds that fresh starting point, so tests cannot affect each other; **tearDown** runs after each one to clean up. Independent tests are vital: a test that only passes when another one ran first is a bug waiting to happen.

Many Python projects use **pytest** instead, which lets you write tests as plain functions with plain `assert` statements and finds them automatically. It also runs unittest tests, so learning unittest first is never wasted.

## How

- `class TestThing(unittest.TestCase):` with methods named `test_...`.
- Assertions: `assertEqual`, `assertNotEqual`, `assertTrue`, `assertFalse`, `assertIn`, `assertIsNone`, `assertAlmostEqual` (for floats).
- `with self.assertRaises(ValueError):` checks that code raises an error.
- `setUp(self)` runs before each test; `tearDown(self)` after each.
- Run with `unittest.main()` in the file, or `python -m unittest` in the project folder.
- One behaviour per test, with a name that says what it checks.

## Common mistakes

**Test methods not starting with `test`.** unittest silently skips them.

**Tests that depend on each other.** Each test must set up what it needs (that is what `setUp` is for).

**Comparing floats with `assertEqual`.** `0.1 + 0.2` fails against 0.3. Use `assertAlmostEqual`.

**Testing too much in one method.** When it fails you do not know which part broke. One behaviour per test.

## Key points

- `unittest.TestCase` classes group tests; each `test_` method checks one behaviour.
- Assertion methods report both values when they fail.
- `setUp` gives each test a fresh starting point; `assertRaises` checks errors.
- pytest runs the same ideas with plain functions and `assert`.
