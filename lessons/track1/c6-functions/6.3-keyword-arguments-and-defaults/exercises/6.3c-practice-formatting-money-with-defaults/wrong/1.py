def money(amount, currency="$", decimals=2, suffix=""):
    return f"{currency}{amount:,.{decimals}f}{suffix}"
