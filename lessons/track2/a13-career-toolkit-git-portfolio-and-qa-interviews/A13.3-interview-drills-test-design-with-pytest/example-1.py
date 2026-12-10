import math


def shipping_cost(weight_kg, express=False):
    if weight_kg <= 0 or weight_kg > 30:
        raise ValueError("weight must be more than 0 and at most 30 kg")
    cost = 500 + 200 * max(0, math.ceil(weight_kg - 1))
    return cost * 2 if express else cost


cases = [  # (id, weight, express, expected)  -- a parametrize table
    ("one kg is the base", 1, False, 500),
    ("just over one kg", 1.01, False, 700),
    ("whole second kg", 2, False, 700),
    ("third kg started", 2.01, False, 900),
    ("maximum weight", 30, False, 6300),
    ("express doubles", 3, True, 1800),
]
for case_id, w, express, want in cases:
    got = shipping_cost(w, express)
    print(f"{'PASS' if got == want else 'FAIL'}  {case_id:20} {got}")
for bad in (0, -1, 30.01):
    try:
        shipping_cost(bad)
        print(f"FAIL  {bad} should raise")
    except ValueError:
        print(f"PASS  {bad} raises ValueError")