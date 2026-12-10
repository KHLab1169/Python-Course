def tip_text(bill_text, percent):
    try:
        bill = float(bill_text)
    except ValueError:
        return "Type the bill amount, like 42.50"
    tip = bill * percent / 100
    return f"Tip {tip:.2f}, total {bill + tip:.2f}"

for typed in ["42.50", "100", "forty"]:
    print(f"{typed!r:>8} -> {tip_text(typed, 15)}")

assert tip_text("100", 15) == "Tip 15.00, total 115.00"
print("all checks passed")