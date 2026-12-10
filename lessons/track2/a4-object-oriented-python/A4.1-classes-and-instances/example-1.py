class BadCart:
    items = []                           # one list, shared by every cart!
    def add(self, item):
        self.items.append(item)

class Cart:
    tax_rate = 0.13                      # a shared constant is fine
    def __init__(self, owner):
        self.owner = owner
        self.items = []                  # each cart gets its own list
    def add(self, item):
        self.items.append(item)

a, b = BadCart(), BadCart()
a.add("tea")
print("bad:", a.items, b.items)

c, d = Cart("ada"), Cart("ben")
c.add("tea")
print("good:", c.items, d.items)
print(vars(c), Cart.tax_rate, c.tax_rate)
c.tax_rate = 0.05
print(vars(c), Cart.tax_rate, d.tax_rate)