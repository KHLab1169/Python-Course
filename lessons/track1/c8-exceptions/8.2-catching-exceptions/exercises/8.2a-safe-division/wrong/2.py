try:
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print(f"{a} / {b} = {a / b}")
except ZeroDivisionError:
    print("You cannot divide by zero.")
