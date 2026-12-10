text = "hello world"
print(text.upper())            # HELLO WORLD
print(text.split())            # ['hello', 'world']

items = [3, 1, 2]
items.append(4)                # add to the end
items.sort()                   # sort in place
print(items)                   # [1, 2, 3, 4]

ages = {"Ana": 31, "Ben": 27}
print(list(ages.keys()))       # ['Ana', 'Ben']
print(ages.get("Cy", 0))       # 0, because Cy is not in the dictionary

# dir() lists everything an object can do. Skip names that start with _.
public = [name for name in dir(text) if not name.startswith("_")]
print(len(public), "string methods, for example:", public[:5])

# A method you may not have tried: zfill pads a string with zeros on the left.
print("42".zfill(5))           # 00042