import math


class Shape:
    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):                          # overrides Shape.area
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


shapes = [Rectangle(3, 4), Circle(1), Shape()]
for shape in shapes:
    print(f"{type(shape).__name__}: {shape.area():.2f}")