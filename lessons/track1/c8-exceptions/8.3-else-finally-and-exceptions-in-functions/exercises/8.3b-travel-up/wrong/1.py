def inner():
    return 1 / 0


def middle():
    return inner()


def outer():
    try:
        middle()
    except ZeroDivisionError as err:
        print("Caught it in outer():", err)


outer()
print("The program keeps running.")
