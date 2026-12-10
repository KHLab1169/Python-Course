import traceback


def inner():
    return 1 / 0               # raises ZeroDivisionError


def middle():
    return inner()             # no try here: the error passes straight through


def outer():
    try:
        middle()
    except ZeroDivisionError:
        print("Caught it in outer(). Here is the path it travelled:")
        traceback.print_exc()


outer()
print("The program keeps running.")