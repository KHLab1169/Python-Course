# Choose what to export

Add __all__ to your greetings module and show what from greetings import * brings in.

## Hints

- __all__ is a list of strings near the top of the module. Only those names are copied by from greetings import *.
- Add a second function, such as farewell, and leave it out of __all__ to see the difference.
- In the test script, check with 'farewell' in dir() whether the name arrived. You can still reach it with a normal import greetings.

## Explanation

__all__ only affects the star import. Normal imports can still reach every name. Most programmers avoid import * in real programs because it hides where names come from, but __all__ is still useful as documentation of a module's public parts.
