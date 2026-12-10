contacts = {
    "Ada Lovelace": {"phone": "555-0100", "email": "ada@example.com"},
    "Alan Turing": {"phone": "555-0199", "email": "alan@example.com"},
}
contacts["Grace Hopper"] = {"phone": "555-0142", "email": "grace@example.com"}
print(contacts["Ada Lovelace"]["email"])
contacts["Alan Turing"]["phone"] = "555-0123"

for name in sorted(contacts):
    info = contacts[name]
    print(f"{name:<14} {info['phone']:<10} {info['email']}")

removed = contacts.pop("Alan Turing", None)
print("removed:", removed is not None, "left:", len(contacts))