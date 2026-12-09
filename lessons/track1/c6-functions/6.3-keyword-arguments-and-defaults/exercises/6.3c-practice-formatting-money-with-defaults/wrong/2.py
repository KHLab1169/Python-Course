def money(amount, currency="$", decimals=2, suffix=""):
    t = f"{currency}{amount:.{decimals}f}"
    return t + " " + suffix if suffix else t
