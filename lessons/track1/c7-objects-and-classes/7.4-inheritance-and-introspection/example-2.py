class Shape:
    def area(self):
        return 0            # a plain Shape has no size; each subclass replaces this

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side ** 2

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return round(3.14159 * self.r ** 2, 2)

for obj in [Square(3), Circle(1), "not a shape"]:
    if isinstance(obj, Shape):
        print(type(obj).__name__, obj.area())
    else:
        print(repr(obj), "is skipped")

settings_name = "side"
sq = Square(5)
print(hasattr(sq, settings_name), getattr(sq, settings_name), getattr(sq, "colour", "no colour set"))