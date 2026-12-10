class Inventory:
    def __init__(self):
        self.items = {}

    def add(self, name, qty):
        self.items[name] = self.items.get(name, 0) + qty

    def has(self, name):
        return self.items.get(name, 0) > 0

    def report(self):
        return [f"{name} x{qty}" for name, qty in self.items.items()]
