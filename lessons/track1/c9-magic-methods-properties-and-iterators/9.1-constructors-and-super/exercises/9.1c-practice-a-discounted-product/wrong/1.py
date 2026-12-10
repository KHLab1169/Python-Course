class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = price
    def price(self):
        return self._price
    def __repr__(self):
        return f"Product({self.name!r}, {self._price})"
class DiscountedProduct(Product):
    def __init__(self, name, price, percent):
        super().__init__(name, price)
        self.percent = percent
    def price(self):
        return round(self._price * (1 - self.percent / 100), 2)
