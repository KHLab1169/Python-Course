# Payments protocol

Define a Protocol for payment methods, implement two, and write a function that accepts any of them.

## Hints

- Define class PaymentMethod(Protocol) with a name attribute and a pay(self, amount_cents) -> str method whose body is just '...'.
- Write two unrelated classes, such as a card and a gift card, that have those members. Neither should inherit from PaymentMethod.
- checkout(method: PaymentMethod, amount_cents) calls method.pay. Add @runtime_checkable if you want isinstance checks.

## Explanation

A Protocol describes a shape rather than a family tree: any class with a matching name and pay fits, which is structural typing. A type checker such as mypy (module 7) will flag a call that passes something without pay. runtime_checkable isinstance checks only that the members exist, not their signatures, so treat it as a sanity check rather than proof.
