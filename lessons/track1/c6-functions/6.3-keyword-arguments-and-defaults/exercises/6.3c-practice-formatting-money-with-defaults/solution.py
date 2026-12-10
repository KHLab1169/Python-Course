def money(amount, currency="$", decimals=2, suffix=""):
    """Format an amount of money."""
    text = f"{currency}{amount:,.{decimals}f}"
    return text + " " + suffix if suffix else text
