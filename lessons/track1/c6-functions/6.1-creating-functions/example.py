def square(number):
    """Return number multiplied by itself."""
    return number * number

def say_hi():
    print('Hi!')          # no return statement, so the function returns None

print(square(4))
print(square(2.5))
result = say_hi()
print(result)
print(square.__doc__)