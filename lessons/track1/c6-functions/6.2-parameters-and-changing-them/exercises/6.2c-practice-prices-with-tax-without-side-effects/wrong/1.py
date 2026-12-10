def with_tax(prices, rate):
    for i, p in enumerate(prices):
        prices[i] = round(p * (1 + rate / 100), 2)
    return prices
