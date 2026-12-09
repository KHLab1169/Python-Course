class Account:
    def __init__(self, owner):
        self.owner = owner
        self.b = 0
    def balance(self):
        return self.b
    def deposit(self, amount):
        self.b += amount
    def withdraw(self, amount):
        self.b -= amount
        return self.b >= 0
class Savings(Account):
    def __init__(self, owner, rate):
        Account.__init__(self, owner)
        self.rate = rate
    def add_interest(self):
        self.b = round(self.b * (1 + self.rate), 2)
