import warnings

prices = {"apple": 0.5, "pear": 0.75}

# Look before you leap: check first.
if "kiwi" in prices:
    print(prices["kiwi"])
else:
    print("no kiwi (checked first)")

# Easier to ask forgiveness: try, then handle the failure.
try:
    print(prices["kiwi"])
except KeyError:
    print("no kiwi (asked forgiveness)")

warnings.warn("these prices are from last week")
print("still running after the warning")