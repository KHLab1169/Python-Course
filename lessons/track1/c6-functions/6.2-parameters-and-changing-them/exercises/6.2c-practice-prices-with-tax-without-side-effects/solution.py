def with_tax(prices, rate):
    """Return a new list of prices increased by rate percent."""
    return [round(p * (1 + rate / 100), 2) for p in prices]
