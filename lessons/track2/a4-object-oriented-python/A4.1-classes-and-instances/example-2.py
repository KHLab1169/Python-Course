class InsufficientFunds(Exception):
    pass

class Account:
    def __init__(self, owner, balance=0):
        if not owner.strip():
            raise ValueError("owner must not be empty")
        if balance < 0:
            raise ValueError("opening balance cannot be negative")
        self.owner, self.balance, self.history = owner, balance, []

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self.balance:
            raise InsufficientFunds(f"{self.owner} has {self.balance}, asked for {amount}")
        self.balance -= amount
        self.history.append(-amount)

acct = Account("Ada", 100)
for amount in [30, 500, -5]:
    try:
        acct.withdraw(amount)
        print(f"withdrew {amount}, balance {acct.balance}")
    except (InsufficientFunds, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
print(acct.history)