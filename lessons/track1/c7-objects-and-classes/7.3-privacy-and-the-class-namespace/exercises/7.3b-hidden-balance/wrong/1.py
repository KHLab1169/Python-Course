class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def get_balance(self):
        return self.balance

    def deposit(self, amount):
        self.balance += amount


acct = Account("Sam", 100)
acct.deposit(25)
print(acct.get_balance())
