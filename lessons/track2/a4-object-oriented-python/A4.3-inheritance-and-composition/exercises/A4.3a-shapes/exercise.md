# Shapes

Build Shape, Circle and Rectangle with area() and perimeter(), calling super().__init__ correctly.

## Hints

- Make Shape inherit from abc.ABC and mark area and perimeter with @abstractmethod.
- Give Shape an __init__(self, name) and a concrete describe() that uses area() and perimeter(); subclasses call super().__init__('circle').
- Check that Shape() raises TypeError, and compare floats with math.isclose in your tests.

## Explanation

The abstract base class states the contract, and Python refuses to create any subclass that has not implemented every abstract method. Each __init__ hands the shared part to super().__init__ instead of setting self.name itself, so changes to Shape's setup flow to every subclass. Forgetting to call super().__init__ is the classic bug: the object is created but missing attributes.
