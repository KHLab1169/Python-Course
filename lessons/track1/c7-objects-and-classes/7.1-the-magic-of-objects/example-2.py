# One operation, many kinds of object
print(len("abc"), len([1, 2, 3, 4]), len(("a", "b")), len({"x": 1}))
print("banana".count("a"), [1, "a", "a"].count("a"))
print(1 + 2, "1" + "2", [1] + [2], (1,) + (2,))
print(type("abc").__name__, type([1]).__name__, type((1,)).__name__)