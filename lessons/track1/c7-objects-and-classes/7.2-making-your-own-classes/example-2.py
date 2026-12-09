class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def is_square(self):
        return self.width == self.height

    def scaled(self, factor):
        return Rectangle(self.width * factor, self.height * factor)

    def describe(self):
        kind = "square" if self.is_square() else "rectangle"
        return f"{self.width}x{self.height} {kind}, area {self.area()}"

r = Rectangle(3, 4)
print(r.describe())
print(r.scaled(2).describe())
print(Rectangle(5, 5).describe())