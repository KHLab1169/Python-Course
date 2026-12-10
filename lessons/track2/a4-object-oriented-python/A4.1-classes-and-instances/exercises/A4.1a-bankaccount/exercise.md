# BankAccount

deposit, withdraw and balance. Raise a custom InsufficientFunds exception when needed.

## Hints

- Store the balance on self in __init__ and give the class deposit, withdraw and balance methods.
- Define class InsufficientFunds(Exception) above the account class; withdraw raises it when the amount is larger than the balance.
- Reject zero or negative amounts with ValueError in both deposit and withdraw, before changing any state.

## Explanation

Validating before changing state means a failed call leaves the account exactly as it was. A dedicated exception type lets callers catch this specific business problem without hiding real bugs such as a TypeError. Real money code uses decimal.Decimal or whole cents, because floats cannot represent 0.10 exactly.
