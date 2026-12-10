class Shape:
    def describe(self):
        return f"Shape with area {round(self.area(), 2)}"
class Rectangle(Shape):
    def __init__(self, w, h):
        self.width, self.height = w, h
    def area(self):
        return self.width * self.height
class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)
