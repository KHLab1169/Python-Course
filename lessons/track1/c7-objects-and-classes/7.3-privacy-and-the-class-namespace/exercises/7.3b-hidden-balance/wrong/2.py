class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    def get_balance(self):
        return balance

    def deposit(self, amount):
        self._balance += amount


acct = Account("Sam", 100)
acct.deposit(25)
print(acct._balance)
