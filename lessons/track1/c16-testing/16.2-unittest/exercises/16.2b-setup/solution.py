# --- account.py ---
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Not enough money in the account")
        self.balance -= amount

# --- test_account.py ---
import unittest
from account import Account

class AccountTest(unittest.TestCase):
    def setUp(self):
        # Runs before EVERY test, so each test starts with a fresh account.
        self.account = Account("Ada", 100)

    def test_starting_balance(self):
        self.assertEqual(self.account.balance, 100)

    def test_deposit(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)

    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 70)

    def test_withdraw_too_much(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(500)
        self.assertEqual(self.account.balance, 100)   # nothing changed

    def test_negative_deposit(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-5)

if __name__ == "__main__":
    unittest.main()

# Run with:  python -m unittest -v
