class Transaction:
    def __init__(self, account):
        self.account = account

    def __enter__(self):
        self.snapshot = dict(self.account)
        print("  begin")
        return self.account

    def __exit__(self, exc_type, exc, tb):
        if exc_type is None:
            print("  commit")
        else:
            self.account.clear()
            self.account.update(self.snapshot)
            print(f"  rollback ({exc_type.__name__}: {exc})")
        return False                           # do not hide the error

acct = {"balance": 100}
with Transaction(acct) as a:
    a["balance"] -= 30
print(acct)

try:
    with Transaction(acct) as a:
        a["balance"] -= 500
        if a["balance"] < 0:
            raise ValueError("overdrawn")
except ValueError:
    print("caller still sees the error")
print(acct)