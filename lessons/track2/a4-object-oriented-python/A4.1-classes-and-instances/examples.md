# Examples for A4.1

## Worked example: A class with state and behaviour

self is the object the method was called on, so road and gym keep separate track lists. The error stopped the chain halfway, which is why Tunnel was added but Bridge was not.

## Example 1: The shared-list trap

The bad cart's list belongs to the class, so Ben's cart shows Ada's tea. Assigning `c.tax_rate` did not change the class: it created a new instance attribute on `c` that hides the class one, while `d` still sees 0.13.

## Example 2: An object that keeps itself valid

Every way of changing the balance goes through a method that checks the rules, so an Account can never end up negative or with a nonsense history. The custom exception lets callers handle "not enough money" separately from programming errors like a negative amount.
