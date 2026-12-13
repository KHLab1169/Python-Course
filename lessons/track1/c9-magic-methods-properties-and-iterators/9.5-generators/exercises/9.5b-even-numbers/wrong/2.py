def evens():
    for n in range(0, 20, 2):
        yield n


print(list(evens()))
