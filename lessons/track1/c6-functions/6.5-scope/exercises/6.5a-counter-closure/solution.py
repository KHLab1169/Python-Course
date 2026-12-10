def make_counter():
    count = 0                     # each counter gets its own count

    def counter():
        nonlocal count            # use the outer count instead of making a new local one
        count += 1
        return count

    return counter                # return the function itself, not counter()

c1 = make_counter()
print(c1(), c1(), c1())
c2 = make_counter()               # a fresh counter starts again at 1
print(c2(), c1())