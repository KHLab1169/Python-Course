import csv
import io
from dataclasses import dataclass

COLUMNS = ("name", "email", "phone")


@dataclass(frozen=True)
class Contact:
    name: str
    email: str
    phone: str  # digits only, or "" when not given


def import_contacts(text):
    """Parse CSV text into (contacts, errors). A missing column raises ValueError."""
    reader = csv.DictReader(io.StringIO(text))
    header = [name.strip().lower() for name in (reader.fieldnames or [])]
    missing = [column for column in COLUMNS if column not in header]
    if missing:
        raise ValueError(f"header: missing column {', '.join(missing)}")
    reader.fieldnames = header
    contacts, errors, first_row = [], [], {}
    for number, row in enumerate(reader, start=2):
        name = (row.get("name") or "").strip()
        email = (row.get("email") or "").strip().lower()
        raw_phone = (row.get("phone") or "").strip()
        phone = "".join(ch for ch in raw_phone if ch.isdigit())
        problems = []
        if not name:
            problems.append("name: must not be empty")
        if email.count("@") != 1 or email.startswith("@") or "." not in email.split("@")[-1] or " " in email:
            problems.append(f"email: not a valid address: {email!r}")
        if raw_phone and (not 7 <= len(phone) <= 15 or any(ch.isalpha() for ch in raw_phone)):
            problems.append(f"phone: must have 7 to 15 digits: {raw_phone!r}")
        if not problems and email in first_row:
            problems.append(f"email: duplicate of row {first_row[email]}")
        if problems:
            errors.extend(f"row {number}: {problem}" for problem in problems)
            continue
        first_row[email] = number
        contacts.append(Contact(name, email, phone))
    return contacts, errors


if __name__ == "__main__":
    text = "Name,Email,Phone\nAna Lima, Ana@Example.com ,+1 (555) 010-2000\n,bob@example\n"
    print(import_contacts(text))
