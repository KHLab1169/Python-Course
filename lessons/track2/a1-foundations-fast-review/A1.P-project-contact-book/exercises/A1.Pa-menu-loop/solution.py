def add_contact(contacts, name, phone, email):
    contacts[name] = {"phone": phone, "email": email}


def search(contacts, query):
    query = query.lower()
    matches = []
    for name in contacts:
        if query in name.lower():
            matches.append(name)
    return matches


def delete_contact(contacts, name):
    return contacts.pop(name, None) is not None


def show(contacts, names):
    if not names:
        print("No contacts.")
    for name in sorted(names):
        info = contacts[name]
        print(f"  {name:<20} {info['phone']:<14} {info['email']}")


def menu(contacts):
    while True:
        print("\n[a]dd  [s]earch  [l]ist  [d]elete  [q]uit")
        choice = input("> ").strip().lower()
        if choice == "a":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            email = input("Email: ").strip()
            add_contact(contacts, name, phone, email)
            print(f"Added {name}.")
        elif choice == "s":
            show(contacts, search(contacts, input("Search for: ")))
        elif choice == "l":
            show(contacts, list(contacts))
        elif choice == "d":
            name = input("Name to delete: ").strip()
            print("Deleted." if delete_contact(contacts, name) else "No such contact.")
        elif choice == "q":
            print("Bye.")
            break
        else:
            print("Unknown choice.")


if __name__ == "__main__":
    book = {}
    add_contact(book, "Ada Lovelace", "555-0100", "ada@example.com")
    assert search(book, "LOVE") == ["Ada Lovelace"]
    menu(book)