# --- calc.py ---
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def divide(a, b):
    return a / b

# --- test_calc.py ---
import unittest
from calc import add, subtract, divide

# Write a unittest.TestCase class here, including a test for dividing by zero.

if __name__ == "__main__":
    unittest.main()
