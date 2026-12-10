def shipping_cost(weight_kg, express=False):
    """Cost in cents: 500 up to 1 kg, plus 200 per started kg above that; express doubles it."""
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    extra = 0 if weight_kg <= 1 else -(-(weight_kg - 1) // 1)
    cost = 500 + 200 * int(extra)
    return cost * 2 if express else cost


import unittest


class TestShippingCost(unittest.TestCase):
    # Write at least four test methods here, each starting with test_.
    pass
