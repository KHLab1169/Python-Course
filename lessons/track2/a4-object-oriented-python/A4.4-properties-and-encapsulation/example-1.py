class Rectangle:
    def __init__(self, width, height):
        self.width = width                 # goes through the setter
        self.height = height

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError(f"width must be positive, got {value}")
        self._width = value

    @property
    def area(self):                        # computed, read-only
        return self._width * self.height

r = Rectangle(3, 4)
print(r.width, r.area)
r.width = 10
print(r.width, r.area, "- area follows the new width")
for action in (lambda: setattr(r, "width", -1), lambda: setattr(r, "area", 99)):
    try:
        action()
    except (ValueError, AttributeError) as error:
        print(f"{type(error).__name__}: {error}")