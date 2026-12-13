def show_ratio(a, b):
    try:
        print(a / b)
        print("done")
    except ZeroDivisionError:
        print("Cannot divide by zero")


show_ratio(6, 3)
show_ratio(1, 0)
