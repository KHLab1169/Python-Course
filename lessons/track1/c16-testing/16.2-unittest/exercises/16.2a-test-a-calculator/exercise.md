# Test a calculator

Write unittest tests for add, subtract and divide functions, including dividing by zero.

## Hints

- Put the functions in calc.py and the tests in test_calc.py, and import the functions into the test file.
- Write a class that inherits from unittest.TestCase, with one test_ method per behaviour. Use assertEqual for exact answers and assertAlmostEqual(..., places=3) for 1 / 3.
- For dividing by zero, write: with self.assertRaises(ZeroDivisionError): followed by the call on the next line.

## Explanation

Each test method checks one behaviour, so a failure tells you exactly which part broke. assertRaises passes only when the code inside the with block raises that exception. A common mistake is comparing floats with assertEqual: 1 / 3 is not exactly 0.333, so use assertAlmostEqual(divide(1, 3), 0.333, places=3). Without places it compares 7 decimal places, and 0.3333… versus 0.333 would still fail.
