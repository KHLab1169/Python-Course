class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @staticmethod
    def is_positive(number):
        return number > 0

    def from_string(cls, text):
        width, height = text.lower().split("x")
        return cls(float(width), float(height))


print(Rectangle.is_positive(-2))
