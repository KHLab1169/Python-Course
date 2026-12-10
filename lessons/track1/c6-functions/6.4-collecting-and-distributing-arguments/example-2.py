def volume(length, width, height):
    return length * width * height

box = [2, 3, 4]
print(volume(*box))

dims = {"height": 10, "length": 1, "width": 5}
print(volume(**dims))

def logged(func, *args, **kwargs):
    print(f"calling {func.__name__} with {args} {kwargs}")
    return func(*args, **kwargs)

print(logged(volume, 2, 2, height=5))
print(logged(round, 3.14159, ndigits=2))