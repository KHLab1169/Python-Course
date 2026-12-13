import re

EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b")
PHONE = re.compile(r"""
    (?<!\d)                 # not in the middle of a longer number
    (?:\+?1[\s.-]?)?        # optional country code
    \(?(\d{3})\)?[\s.-]?    # area code, parentheses optional
    (\d{3})[\s.-]?
    (\d{4})
    (?!\d)
""", re.VERBOSE)


def extract(text):
    emails = EMAIL.findall(text)
    phones = [f"({a}) {b}-{c}" for a, b, c in PHONE.findall(text)]
    return emails, phones


if __name__ == "__main__":
    text = (
        "Contact noor.r+py@example.co.uk or sales@shop.ca. "
        "Call (514) 555-0199, 438.555.0123 or +1 450-555-0100. "
        "Order 2026-10-31 and ID 12345678901234 are not phones."
    )
    emails, phones = extract(text)
    print(emails)
    print(phones)
    assert emails == ["noor.r+py@example.co.uk", "sales@shop.ca"]
    assert phones == ["(514) 555-0199", "(438) 555-0123", "(450) 555-0100"]