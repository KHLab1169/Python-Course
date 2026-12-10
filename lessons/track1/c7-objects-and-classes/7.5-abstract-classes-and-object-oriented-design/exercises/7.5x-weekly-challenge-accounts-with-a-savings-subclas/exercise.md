# Weekly challenge: Accounts with a savings subclass

This challenge mixes chapter 7: a class with methods, an attribute set in a method, and a subclass.

Write a class Account and a subclass Savings.

Specification:
- Account(owner) starts with a balance of 0. balance() returns it.
- deposit(amount) adds the amount.
- withdraw(amount) takes the amount out and returns True, but if the balance is too small it changes nothing and returns False.
- Savings(owner, rate) is an Account that also has add_interest(), which adds balance * rate, rounded to 2 decimals.

Examples:
- a = Account("Ada"); a.deposit(50); a.withdraw(20) returns True and a.balance() is 30
- s = Savings("Bo", 0.05); s.deposit(200); s.add_interest() leaves s.balance() at 210.0

Edge cases: withdrawing more than the balance returns False; a Savings is also an Account (isinstance).

## Hints

- Store the balance on self in __init__ and change it in the methods.
- In withdraw, check first and return False before changing anything.
- class Savings(Account): inherits everything; its __init__ calls Account.__init__(self, owner) and then stores the rate.

## Explanation

Checking before changing keeps the account consistent: a refused withdrawal leaves no trace. The subclass only adds what is new, so deposit and withdraw come for free and a Savings passes isinstance(s, Account).
