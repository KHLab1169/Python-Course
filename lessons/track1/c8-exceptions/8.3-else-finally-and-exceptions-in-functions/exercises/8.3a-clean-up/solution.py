def show_ratio(a, b):
    try:
        print(a / b)
    except ZeroDivisionError:
        print("Cannot divide by zero")
    finally:
        print("done")


show_ratio(6, 3)
show_ratio(1, 0)
