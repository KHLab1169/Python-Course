class Shape:
    def area(self):
        return 0            # a plain Shape has no size; subclasses replace this

    def describe(self):
        return f"{type(self).__name__} with area {round(self.area(), 2)}"


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)
