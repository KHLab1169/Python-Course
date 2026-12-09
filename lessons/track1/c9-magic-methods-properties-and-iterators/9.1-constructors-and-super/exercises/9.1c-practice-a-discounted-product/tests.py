"""Hidden tests for exercise 9.1c, "Practice: A discounted product".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Product')
def test_product():
    p = Product('tea', 4.0)
    assert p.price() == 4.0 and p.name == 'tea'


@case('Discount')
def test_discount():
    assert DiscountedProduct('tea', 4.0, 25).price() == 3.0
    assert DiscountedProduct('cake', 9.99, 10).price() == 8.99


@case('repr uses the class name')
def test_repr_uses_the_class_name():
    assert repr(Product('tea', 4.0)) == "Product('tea', 4.0)"
    assert repr(DiscountedProduct('tea', 4.0, 25)).startswith('DiscountedProduct('), 'Use type(self).__name__ so subclasses show their own name'


@case('Calls super().__init__')
def test_calls_super_init():
    import re
    assert re.search(r'super\(\)\.__init__', code), 'DiscountedProduct should call super().__init__(name, price)'
