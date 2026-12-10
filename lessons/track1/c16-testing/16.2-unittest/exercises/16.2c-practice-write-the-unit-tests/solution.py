def shipping_cost(weight_kg, express=False):
    """Cost in cents: 500 up to 1 kg, plus 200 per started kg above that; express doubles it."""
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    extra = 0 if weight_kg <= 1 else -(-(weight_kg - 1) // 1)
    cost = 500 + 200 * int(extra)
    return cost * 2 if express else cost


import unittest


class TestShippingCost(unittest.TestCase):
    def test_up_to_one_kg(self):
        self.assertEqual(shipping_cost(0.5), 500)
        self.assertEqual(shipping_cost(1), 500)

    def test_each_started_kg(self):
        self.assertEqual(shipping_cost(1.2), 700)
        self.assertEqual(shipping_cost(2), 700)
        self.assertEqual(shipping_cost(2.01), 900)

    def test_express_doubles(self):
        self.assertEqual(shipping_cost(1, express=True), 1000)
        self.assertEqual(shipping_cost(3, express=True), 1800)

    def test_bad_weight(self):
        with self.assertRaises(ValueError):
            shipping_cost(0)
        with self.assertRaises(ValueError):
            shipping_cost(-2)
