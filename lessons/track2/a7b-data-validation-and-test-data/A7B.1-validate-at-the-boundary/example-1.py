import re

quantity = True
print("isinstance(True, int):", isinstance(quantity, int))
print("whole number check:", isinstance(quantity, int) and not isinstance(quantity, bool))

code = "ABC-1234xyz"
print("re.match:    ", bool(re.match(r"[A-Z]{3}-\d{4}", code)))
print("re.fullmatch:", bool(re.fullmatch(r"[A-Z]{3}-\d{4}", code)))
