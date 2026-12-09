# Bank account

Write an Account class with deposit, withdraw and a balance attribute. Refuse withdrawals larger than the balance.

## Hints

- Store the balance on self in __init__, starting at 0 or at an amount passed in.
- deposit adds to self.balance. withdraw should first compare the amount with self.balance.
- In withdraw, use if amount > self.balance: print a refusal and return without changing anything; otherwise subtract.

## Explanation

The account keeps its own balance between method calls, which is exactly what objects are for. withdraw checks before changing anything, so a refused withdrawal leaves the balance untouched. A common mistake is writing balance -= amount without self., which tries to change a local variable that does not exist and raises an UnboundLocalError.
