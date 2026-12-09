# Practice: A discounted product

Write a class Product and a subclass DiscountedProduct.

Specification:
- Product(name, price) stores both; price() returns the price; __repr__ returns f"{ClassName}({name!r}, {price})", using the actual class name.
- DiscountedProduct(name, price, percent) calls super().__init__ for the name and price, stores percent, and overrides price() to return the price reduced by percent, rounded to 2 decimals.

Examples:
- Product("tea", 4.0).price() returns 4.0
- DiscountedProduct("tea", 4.0, 25).price() returns 3.0
- repr(Product("tea", 4.0)) returns "Product('tea', 4.0)"

Edge cases: repr of a DiscountedProduct starts with DiscountedProduct(.

## Hints

- Call super().__init__(name, price) first, then store percent.
- Override price() and reuse the parent's value with super().price().
- type(self).__name__ makes __repr__ correct for subclasses.

## Explanation

super() reuses the parent's setup and behaviour instead of copying it, so a change in Product (say, validation) applies to discounted products too. A __repr__ built from type(self).__name__ stays correct in every subclass.
