class Account:
    """A simple bank account."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return f"Refused: {self.owner} has only {self.balance}"
        self.balance -= amount
        return self.balance

ada = Account("Ada", 100)
ben = Account("Ben")
ada.deposit(50)
ben.deposit(20)
print(ada.owner, ada.balance)
print(ben.owner, ben.balance)
print(ada.withdraw(500))
print(Account.deposit(ben, 5))