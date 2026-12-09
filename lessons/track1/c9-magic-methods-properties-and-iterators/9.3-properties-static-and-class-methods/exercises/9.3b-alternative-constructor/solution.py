class Rectangle:
    def __init__(self, width, height):
        if not (Rectangle.is_positive(width) and Rectangle.is_positive(height)):
            raise ValueError("width and height must be positive")
        self.width = width
        self.height = height

    @staticmethod
    def is_positive(number):
        return number > 0

    @classmethod
    def from_string(cls, text):
        width, height = text.lower().split("x")
        return cls(float(width), float(height))

    def __repr__(self):
        return f"Rectangle({self.width:g}, {self.height:g})"


r = Rectangle.from_string("3x4")
print(r, r.width * r.height)         # Rectangle(3, 4) 12.0
print(Rectangle.is_positive(-2))     # False