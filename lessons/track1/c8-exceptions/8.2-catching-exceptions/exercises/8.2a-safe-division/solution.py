try:
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print(f"{a} / {b} = {a / b}")
except ValueError:
    print("Please type numbers only, like 12 or 3.5.")
except ZeroDivisionError:
    print("You cannot divide by zero.")

# Sample runs:
#   10 and 4   -> 10.0 / 4.0 = 2.5
#   10 and 0   -> You cannot divide by zero.
#   ten        -> Please type numbers only, like 12 or 3.5.