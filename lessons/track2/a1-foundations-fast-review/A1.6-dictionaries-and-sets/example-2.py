python = {"ada", "ben", "cy", "dee"}
rust = {"cy", "dee", "eve"}
print(sorted(python & rust), sorted(python | rust))
print(sorted(python - rust), sorted(python ^ rust))
print({"cy"} <= rust, "eve" in python)

stock = {"tea": 5}
items = stock.items()
stock["cake"] = 2
print(items)
print(list(dict.fromkeys(["b", "a", "b", "c", "a"])))