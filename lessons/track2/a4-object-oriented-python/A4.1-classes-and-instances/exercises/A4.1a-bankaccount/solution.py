class InsufficientFunds(Exception):
    """Raised when a withdrawal is larger than the balance."""


class BankAccount:
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self._balance:
            raise InsufficientFunds(
                f"{self.owner} has {self._balance:.2f}, cannot withdraw {amount:.2f}"
            )
        self._balance -= amount
        return self._balance

    def balance(self):
        return self._balance


if __name__ == "__main__":
    acct = BankAccount("Noor", 100)
    acct.deposit(50)
    acct.withdraw(30)
    print(acct.owner, acct.balance())
    try:
        acct.withdraw(500)
    except InsufficientFunds as e:
        print("InsufficientFunds:", e)
    assert acct.balance() == 120