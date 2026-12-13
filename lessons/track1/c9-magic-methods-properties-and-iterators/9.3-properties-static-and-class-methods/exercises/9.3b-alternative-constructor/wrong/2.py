class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def is_positive(self, number):
        return number > 0

    @classmethod
    def from_string(cls, text):
        width, height = text.lower().split("x")
        return cls(float(width), float(height))


r = Rectangle.from_string("3x4")
print(r.width * r.height)
