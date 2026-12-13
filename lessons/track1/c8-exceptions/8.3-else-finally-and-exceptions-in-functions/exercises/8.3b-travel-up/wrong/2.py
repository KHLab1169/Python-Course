import traceback


def inner():
    return 1 / 0


def outer():
    try:
        inner()
    except ZeroDivisionError:
        traceback.print_exc()


outer()
