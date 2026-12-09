class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):                    # computed every time it is read
        return self.width * self.height

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):            # checked every time it is set
        if value <= 0:
            raise ValueError(f"width must be positive, got {value}")
        self._width = value

r = Rectangle(3, 4)
print(r.area)
r.width = 10
print(r.area)
try:
    r.width = -2
except ValueError as error:
    print("ValueError:", error)
try:
    r.area = 99
except AttributeError as error:
    print("AttributeError:", error)