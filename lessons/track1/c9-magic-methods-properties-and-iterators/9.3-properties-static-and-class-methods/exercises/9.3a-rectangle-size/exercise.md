# Rectangle size

Give a Rectangle a size property that gets and sets (width, height) together.

## Hints

- Keep width and height as ordinary attributes set in __init__.
- Decorate a method named size with @property and return (self.width, self.height).
- Add @size.setter on a second method named size that unpacks the value: self.width, self.height = value.

## Explanation

size has no storage of its own; it is calculated from width and height and splits a new pair back into them, so the two can never disagree. The decorator form is the same as writing size = property(get_size, set_size) with two ordinary methods. A common mistake is giving the getter and setter different names: both must be called size.
