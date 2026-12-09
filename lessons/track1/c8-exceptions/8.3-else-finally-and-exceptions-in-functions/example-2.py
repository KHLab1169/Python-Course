def parse_price(text):
    return float(text.strip("$"))          # may raise ValueError

def order_total(lines):
    return sum(parse_price(p) for p in lines)

def checkout(lines):
    try:
        return f"total ${order_total(lines):.2f}"
    except ValueError as error:
        return f"could not check out: {error}"

print(checkout(["$4.50", "$2.25"]))
print(checkout(["$4.50", "free"]))