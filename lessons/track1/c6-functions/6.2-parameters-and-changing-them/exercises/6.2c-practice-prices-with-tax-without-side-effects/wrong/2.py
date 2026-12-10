def with_tax(prices, rate):
    return [round(p * rate / 100, 2) for p in prices]
