by_person = {}
by_person.setdefault("Ada", []).append("tea")
by_person.setdefault("Ben", []).append("coffee")
by_person.setdefault("Ada", []).append("scone")
print(by_person)
print(list(by_person.items()))
print("Ada:", ", ".join(by_person["Ada"]))

stock = {"tea": 10, "coffee": 4}
print("scones left:", stock.get("scone", 0))