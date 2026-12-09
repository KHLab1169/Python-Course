def make_multiplier(factor):
    def multiply(n):
        return n * factor        # factor comes from the enclosing call
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(10), triple(10))

def make_counter():
    count = 0
    def step():
        nonlocal count           # change the enclosing function's name
        count += 1
        return count
    return step

a = make_counter()
b = make_counter()
print(a(), a(), a(), b())