class Inventory:
    def __init__(self):
        self.items = {}

    def add(self, name, qty):
        if name in self.items:
            self.items[name] += qty
        else:
            self.items[name] = qty

    def has(self, name):
        if name in self.items and self.items[name] > 0:
            return True
        else:
            return False

    def report(self):
        lines = []
        for name in self.items:
            lines.append(name + " x" + str(self.items[name]))
        return lines
