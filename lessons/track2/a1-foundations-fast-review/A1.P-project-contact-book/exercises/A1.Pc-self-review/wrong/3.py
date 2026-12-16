# Self-review of the contact book from 1.Pb:
# 1. One job per function: normalize_phone cleans a number, show only prints, do_add asks for one
#    contact, menu dispatches choices. The first draft (1.Pa) had the input prompts inside menu();
#    moving the "add" prompts into do_add() kept menu() under 20 lines.
# 2. Docstrings: one sentence each, saying what the function returns or does. Try help(add_contact).
# 3. Testability: logic functions take the dict and return values instead of printing, so the
#    asserts at the bottom can check them. Only show(), do_add() and menu() touch the screen.
# 4. Errors tried by hand: empty name, duplicate in different case, phone "abc", email without
#    "@", Ctrl+D at the prompt. None of them crashes.
PHONE_SEPARATORS = " -.()"


def normalize_phone(phone):
    """Return the phone as digits (with an optional leading +), or None if invalid."""
    phone = phone.strip()
    prefix = "+" if phone.startswith("+") else ""
    digits = ""
    for ch in phone.removeprefix("+"):
        if ch.isdigit():
            digits += ch
        elif ch not in PHONE_SEPARATORS:
            return None
    if not 7 <= len(digits) <= 15:
        return None
    return prefix + digits


def find_name(contacts, name):
    """Return the stored spelling of name (case-insensitive), or None."""
    for stored in contacts:
        if stored.lower() == name.strip().lower():
            return stored
    return None


def add_contact(contacts, name, phone, email):
    """Add a contact. Return an error message, or None on success."""
    name = name.strip()
    if not name:
        return "Name cannot be empty."
    if find_name(contacts, name):
        return f"{name} is already in the book."
    clean_phone = normalize_phone(phone)
    if clean_phone is None:
        return "Phone must have 7 to 15 digits; spaces, dashes, dots and brackets are allowed."
    user, at, domain = email.strip().partition("@")
    if email.strip() and (not user or not at or "." not in domain):
        return "Email must look like name@example.com."
    contacts[name] = {"phone": clean_phone, "email": email.strip()}
    return None


def search(contacts, query):
    """Return names containing query, ignoring case."""
    query = query.strip().lower()
    matches = []
    for name in contacts:
        if query in name.lower():
            matches.append(name)
    return matches


def delete_contact(contacts, name):
    """Delete by name, ignoring case. Return True if something was removed."""
    stored = find_name(contacts, name)
    if stored is None:
        return False
    del contacts[stored]
    return True


def show(contacts, names):
    """Print the given contacts sorted by name."""
    if not names:
        print("No contacts.")
    for name in sorted(names, key=str.lower):
        info = contacts[name]
        print(f"  {name:<20} {info['phone']:<16} {info['email']}")


def do_add(contacts):
    """Ask for the fields and report the result."""
    error = add_contact(contacts, input("Name: "), input("Phone: "), input("Email (optional): "))
    print(error or "Added.")


def menu(contacts):
    """Run the text menu until the user quits or input ends."""
    while True:
        print("\n[a]dd  [s]earch  [l]ist  [d]elete  [q]uit")
        try:
            choice = input("> ").strip().lower()
            if choice == "a":
                name = input("Name: ")
                phone = input("Phone: ")
                email = input("Email (optional): ")
                error = add_contact(contacts, name, phone, email)
                if error:
                    print(error)
                else:
                    print("Added.")
            elif choice == "s":
                show(contacts, search(contacts, input("Search for: ")))
            elif choice == "l":
                show(contacts, list(contacts))
            elif choice == "d":
                print("Deleted." if delete_contact(contacts, input("Name: ")) else "No such contact.")
            elif choice == "q":
                break
            else:
                print("Unknown choice. Type a, s, l, d or q.")
        except (EOFError, KeyboardInterrupt):
            break
    print("Bye.")


if __name__ == "__main__":
    book = {}
    assert add_contact(book, "Ada Lovelace", "(514) 555-0100", "ada@example.com") is None
    assert add_contact(book, "ada lovelace", "5550100", "") is not None   # duplicate
    assert add_contact(book, "Bob", "call me", "") is not None            # bad phone
    assert book["Ada Lovelace"]["phone"] == "5145550100"
    menu(book)
