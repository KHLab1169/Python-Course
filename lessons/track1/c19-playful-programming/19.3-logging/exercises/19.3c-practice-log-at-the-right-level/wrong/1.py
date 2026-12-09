def process(orders, log):
    total = 0
    for item, quantity, price in orders:
        if quantity == 0:
            print(f"{item}: quantity 0, skipped")
        elif quantity < 0:
            print(f"{item}: negative quantity {quantity}")
        else:
            line = quantity * price
            total += line
            print(f"{item} x {quantity} = {line}")
    return total
