# Dataclass conversion

Rewrite two earlier classes as dataclasses, one frozen, with default factories.

## Hints

- Pick two earlier classes whose __init__ only stores values, for example a contact record and Vector2D.
- Turn each __init__ parameter into an annotated field; use field(default_factory=list) for any list default.
- Use frozen=True for the vector so it is hashable, keep its arithmetic methods, and put validation in __post_init__.

## Explanation

The dataclass versions are shorter and gain a readable repr and value-based equality for free. default_factory gives every Contact its own list, avoiding the mutable-default trap from lesson 1.7. __post_init__ runs right after the generated __init__, which is the place for validation and normalisation such as cleaning up the phone number.
