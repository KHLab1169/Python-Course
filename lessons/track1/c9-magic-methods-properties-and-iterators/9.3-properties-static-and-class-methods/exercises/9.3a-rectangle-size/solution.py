class Rectangle:
    def __init__(self, width=0, height=0):
        self.width = width
        self.height = height

    @property
    def size(self):
        return self.width, self.height

    @size.setter
    def size(self, value):
        self.width, self.height = value      # unpack the pair


r = Rectangle(2, 3)
print(r.size)               # (2, 3)
r.size = 10, 5              # sets both at once
print(r.width, r.height)    # 10 5