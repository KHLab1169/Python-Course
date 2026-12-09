class Wallet:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0
    def deposit(self, amount):
        if amount <= 0:
            return False
        self._balance += amount
        return True
    def withdraw(self, amount):
        if amount <= 0:
            return False
        self._balance -= amount
        if self._balance < 0:
            return False
        return True
    def balance(self):
        return self._balance
