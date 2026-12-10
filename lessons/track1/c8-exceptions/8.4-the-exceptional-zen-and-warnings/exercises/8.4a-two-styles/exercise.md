# Two styles

Read a key from a dictionary two ways: check with in first, then try and catch KeyError. Say when you would use each.

## Hints

- Version one: if name in ages: return ages[name], otherwise return None.
- Version two: try: return ages[name] and except KeyError: return None.
- Think about which style reads better when the key is usually present, and which when it is often missing. dict.get is a third option worth mentioning.

## Explanation

Python programmers often prefer trying first, because it does the work once and handles the rare failure separately, and because the situation cannot change between the check and the use. Checking first is fine when it is cheap and clear. A common mistake is wrapping a large block in try, which can catch a KeyError from somewhere you did not expect.
