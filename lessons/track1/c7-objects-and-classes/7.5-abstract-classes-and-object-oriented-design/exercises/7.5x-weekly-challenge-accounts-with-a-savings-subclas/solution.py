class Account:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0

    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            return False
        self._balance -= amount
        return True


class Savings(Account):
    def __init__(self, owner, rate):
        Account.__init__(self, owner)
        self.rate = rate

    def add_interest(self):
        self._balance = round(self._balance + self._balance * self.rate, 2)
