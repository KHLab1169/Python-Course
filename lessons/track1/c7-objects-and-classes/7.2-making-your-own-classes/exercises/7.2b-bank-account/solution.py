class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Refused: {self.owner} has only {self.balance}.")
            return False
        self.balance -= amount
        return True


acct = Account("Noor", 100)
acct.deposit(50)        # balance 150
acct.withdraw(30)       # balance 120
acct.withdraw(500)      # refused, balance stays 120
print(acct.balance)     # 120