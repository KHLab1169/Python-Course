class Wallet:
    """Money in, money out, never below zero."""

    def __init__(self, owner):
        self.owner = owner
        self._balance = 0

    def deposit(self, amount):
        if amount <= 0:
            return False        # refused: nothing changes
        self._balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            return False        # refused: nothing changes
        self._balance -= amount
        return True

    def balance(self):
        return self._balance
