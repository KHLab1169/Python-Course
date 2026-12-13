class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @staticmethod
    def is_positive(number):
        return number > 0

    @classmethod
    def from_string(cls, text):
        width, height = text.split("x")
        return cls(width, height)


r = Rectangle.from_string("3x4")
print(r.width, r.height)
