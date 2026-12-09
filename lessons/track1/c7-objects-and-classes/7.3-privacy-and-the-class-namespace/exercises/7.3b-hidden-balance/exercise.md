# Hidden balance

Rename the balance in your Account class to _balance and add a get_balance method. Try reading a __secret attribute from outside and see what happens.

## Hints

- A single leading underscore is only a polite signal: self._balance still works from outside, but people know not to touch it.
- get_balance just returns self._balance.
- Store self.__secret in __init__, then check '__secret' in dir(acct) from outside and look for the mangled name _Account__secret instead.

## Explanation

Python has no truly private attributes. One underscore tells other programmers an attribute is internal; two underscores make Python rename it to _ClassName__name so it cannot be used by accident from outside. Use one underscore almost always. A common mistake is thinking two underscores make data secure: anyone who knows the mangled name can still read it.
