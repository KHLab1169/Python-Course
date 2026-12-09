# Practice: A wallet that protects its balance

Write a class Wallet that keeps its balance in a private attribute _balance.

Specification:
- Wallet(owner) starts with a balance of 0; the owner is stored in the attribute owner.
- deposit(amount) adds money; withdraw(amount) removes it. Each returns True when it worked and False when it was refused.
- Both refuse an amount that is not positive, and withdraw refuses an amount bigger than the balance. A refused call leaves the balance unchanged.
- balance() returns the current balance.

Examples:
- w = Wallet("Ada"); w.deposit(50); w.withdraw(20); w.balance() returns 30

Edge cases: withdrawing exactly the balance is allowed and leaves 0.

## Hints

- The leading underscore says "internal: use the methods".
- Check first, then change _balance, so a refused call changes nothing: return False before touching it, and True after a change that worked.
- balance() is a method that simply returns self._balance.

## Explanation

Keeping the balance behind methods means every change goes through the same checks. The order matters: subtracting first and checking afterwards would leave a negative balance behind. Chapter 8 shows raising an error instead of returning False, which a caller can't accidentally ignore.
