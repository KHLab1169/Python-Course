class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance     # one underscore: "internal, please don't touch"
        self.__secret = "1234"      # two underscores: the name gets mangled

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        self._balance += amount


acct = Account("Noor", 100)
acct.deposit(25)
print(acct.get_balance())           # 125
print(acct._balance)                # 125: it still works, it is only a convention

print("__secret" in dir(acct))      # False: the plain name is gone
print(acct._Account__secret)        # 1234: Python renamed it
# acct.__secret would stop the program with an AttributeError.