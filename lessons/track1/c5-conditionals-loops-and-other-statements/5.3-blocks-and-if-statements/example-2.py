name = "   "
if name.strip():
    print(f"Hello, {name}!")
else:
    print("You didn't type a name.")

cart = []
print("Cart:", "empty" if not cart else f"{len(cart)} items")
cart.append("tea")
print("Cart:", "empty" if not cart else f"{len(cart)} items")

age = 17
if age >= 13:
    if age < 18:
        print("teenager")