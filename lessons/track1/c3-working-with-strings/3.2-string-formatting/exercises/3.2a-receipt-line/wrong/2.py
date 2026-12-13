item = "Coffee"
qty = 2
price = 3.5
print(f"{item} x{qty} = ${qty * price:.2f}")
print("{} x{} = ${:.2f}".format(item, qty, qty * price))
print("%s x%d = $%d" % (item, qty, qty * price))
