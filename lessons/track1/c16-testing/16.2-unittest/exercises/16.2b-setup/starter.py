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

# Write a TestCase with a setUp method that makes a fresh Account for each test.

if __name__ == "__main__":
    unittest.main()
