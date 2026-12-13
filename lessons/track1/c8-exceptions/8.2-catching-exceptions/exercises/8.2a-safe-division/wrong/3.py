try:
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print(f"{a} / {b} = {a / b}")
except (ValueError, ZeroDivisionError):
    print("Something went wrong: maybe you divided by zero?")
