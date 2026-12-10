class Wallet:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0
    def deposit(self, amount):
        self._balance += amount
        return True
    def withdraw(self, amount):
        if amount > self._balance:
            return False
        self._balance -= amount
        return True
    def balance(self):
        return self._balance
