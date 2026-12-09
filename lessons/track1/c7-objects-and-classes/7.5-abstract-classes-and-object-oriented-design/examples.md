# Examples for 7.5

## Worked example: A class that insists on a method

Exporter describes what every exporter must do but cannot be used on its own. The @abstractmethod line is a decorator; for now read it as a label meaning "subclasses must provide this". A subclass that forgets export cannot be created either.

## Example 1: An abstract base class that enforces a contract

Both subclasses get `broadcast` for free and only supply `send`. A subclass that forgets `send` cannot even be created: the TypeError names the missing method (uncomment `Forgetful()` to see it).

## Example 2: From a description to classes

The nouns became classes and the verbs became methods. `is_overdue` lives on Loan because it uses the loan's due date. A member is just a name here: not every noun needs its own class until it has behaviour of its own.
