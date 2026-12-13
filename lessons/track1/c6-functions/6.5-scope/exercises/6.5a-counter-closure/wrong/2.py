count = 0


def make_counter():
    def counter():
        global count
        count += 1
        return count

    return counter


c1 = make_counter()
print(c1(), c1(), c1())
