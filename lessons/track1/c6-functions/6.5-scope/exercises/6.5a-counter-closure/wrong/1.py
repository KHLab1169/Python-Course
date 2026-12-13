def make_counter():
    count = 0

    def counter():
        count += 1
        return count

    return counter


c1 = make_counter()
print(c1(), c1(), c1())
