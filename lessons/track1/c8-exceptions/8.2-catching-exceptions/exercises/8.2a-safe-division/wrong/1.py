try:
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print(f"{a} / {b} = {a / b}")
except ValueError:
    print("Please type numbers only, like 12 or 3.5.")
