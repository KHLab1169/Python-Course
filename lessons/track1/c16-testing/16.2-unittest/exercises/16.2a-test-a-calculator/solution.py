# --- calc.py ---
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def divide(a, b):
    return a / b          # dividing by zero raises ZeroDivisionError by itself

# --- test_calc.py ---
import unittest
from calc import add, subtract, divide

class CalculatorTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(4, 10), -6)

    def test_divide(self):
        self.assertEqual(divide(10, 4), 2.5)
        self.assertAlmostEqual(divide(1, 3), 0.333, places=3)   # floats are rarely exact

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):   # the test passes only if this raises
            divide(5, 0)

if __name__ == "__main__":
    unittest.main()

# Run the tests from the folder that holds both files:
#   python -m unittest -v
