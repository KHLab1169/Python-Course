class Rectangle:
    def __init__(self, width=0, height=0):
        self.width = width
        self.height = height

    @property
    def size(self):
        return self.width, self.height


r = Rectangle(2, 3)
print(r.size)
