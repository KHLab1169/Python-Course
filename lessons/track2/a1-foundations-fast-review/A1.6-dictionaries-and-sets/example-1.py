orders = [("ada", "tea"), ("ben", "coffee"), ("ada", "scone"), ("cy", "tea")]
by_person = {}
for person, item in orders:
    by_person.setdefault(person, []).append(item)
print(by_person)

defaults = {"size": "M", "milk": True}
print(defaults | {"size": "L"}, "| unchanged:", defaults)

keys = {1: "int", True: "bool", 1.0: "float"}
print(keys, "- 1, True and 1.0 are the same key")
try:
    {[1, 2]: "list"}
except TypeError as error:
    print("TypeError:", error)