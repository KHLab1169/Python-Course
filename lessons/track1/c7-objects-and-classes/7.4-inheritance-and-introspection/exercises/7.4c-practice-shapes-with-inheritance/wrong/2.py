class Shape:
    def describe(self):
        return f"{type(self).__name__} with area {round(self.area(), 2)}"
class Rectangle(Shape):
    def __init__(self, w, h):
        self.width, self.height = w, h
    def area(self):
        return self.width * self.height
class Square(Shape):
    def __init__(self, side):
        self.width = self.height = side
    def area(self):
        return self.width ** 2
