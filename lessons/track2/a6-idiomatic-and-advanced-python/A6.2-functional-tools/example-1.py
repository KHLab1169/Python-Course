import operator

OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}

def calculate(a, op, b):
    return OPS[op](a, b)

print([calculate(6, op, 3) for op in OPS])

def apply_twice(func, value):
    return func(func(value))

def make_multiplier(n):
    return lambda x: x * n

triple = make_multiplier(3)
print(apply_twice(triple, 2), apply_twice(str.upper, "hi"), list(map(triple, [1, 2, 3])))
print(list(map(str.strip, ["  tea ", "cake  "])), list(filter(None, [0, 1, "", "x", None, []])))