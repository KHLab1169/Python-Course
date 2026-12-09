class Account:
    def __init__(self, owner):
        self.owner = owner
        self.b = 0
    def balance(self):
        return self.b
    def deposit(self, amount):
        self.b += amount
    def withdraw(self, amount):
        if amount > self.b:
            return False
        self.b -= amount
        return True
class Savings:
    def __init__(self, owner, rate):
        self.owner = owner
        self.rate = rate
        self.b = 0
    def balance(self):
        return self.b
    def deposit(self, amount):
        self.b += amount
    def add_interest(self):
        self.b = round(self.b * (1 + self.rate), 2)
