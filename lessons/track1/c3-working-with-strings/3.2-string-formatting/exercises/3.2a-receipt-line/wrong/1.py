item = "Coffee"
qty = 2
price = 3.5
print(f"{item} x{qty} = ${qty * price}")
print("{} x{} = ${}".format(item, qty, qty * price))
print("%s x%d = $%s" % (item, qty, qty * price))
