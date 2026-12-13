class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Refused")
            return False
        self.balance -= amount
        return True


acct = Account("Sam", 100)
acct.deposit(50)
print(acct.balance)
