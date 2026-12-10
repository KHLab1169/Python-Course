import unittest

class Account:
    def __init__(self, balance=0):
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount

class AccountTest(unittest.TestCase):
    def setUp(self):
        self.account = Account(100)          # a fresh account for every test

    def test_deposit_adds(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)

    def test_withdraw_subtracts(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 70)

    def test_cannot_overdraw(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(500)
        self.assertEqual(self.account.balance, 100)

    def test_rejects_negative_deposit(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-5)

import io, re
stream = io.StringIO()
unittest.main(argv=["tests"], exit=False, verbosity=2, testRunner=unittest.TextTestRunner(stream=stream, verbosity=2))
print(re.sub(r" in [\d.]+s", "", stream.getvalue()).strip())     # timings differ per run, so they are dropped