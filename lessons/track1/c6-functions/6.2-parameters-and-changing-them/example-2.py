def with_tax(prices, rate):
    """Return a new list; the caller's list is left alone."""
    return [round(p * (1 + rate), 2) for p in prices]

def apply_tax(prices, rate):
    """Change the caller's list in place."""
    for i in range(len(prices)):
        prices[i] = round(prices[i] * (1 + rate), 2)

original = [10, 20]
print(with_tax(original, 0.15), original)
apply_tax(original, 0.15)
print(original)