# Practice: Shapes with inheritance

Write a base class Shape and two subclasses, Rectangle and Square.

Specification:
- Shape has a method describe() that returns f"{name} with area {area}", where name is the class name and area comes from self.area(), rounded to 2 decimals.
- Rectangle(width, height) defines area().
- Square(side) is a Rectangle whose width and height are both side; call super().__init__ instead of repeating code.

Examples:
- Rectangle(3, 4).describe() returns "Rectangle with area 12"
- Square(2.5).describe() returns "Square with area 6.25"

Edge cases: isinstance(Square(1), Rectangle) and isinstance(Square(1), Shape) are both True.

## Hints

- describe lives in Shape and calls self.area(), which each subclass provides.
- type(self).__name__ gives the real class name of the object.
- Square inherits from Rectangle and calls super().__init__(side, side).

## Explanation

Writing describe once in the base class and letting it call self.area() means every subclass gets it for free. Square reuses Rectangle's setup through super(), so a change to Rectangle applies to squares too.
