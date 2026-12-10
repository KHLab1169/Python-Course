def price_label(amount, currency="$", decimals=2, suffix=""):
    return f"{currency}{amount:,.{decimals}f}{suffix}"

print(price_label(1234.5))
print(price_label(1234.5, "€"))
print(price_label(99, decimals=0))
print(price_label(15, suffix=" per month", currency="£"))