class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance  # rename to _balance

    # add get_balance(self)
