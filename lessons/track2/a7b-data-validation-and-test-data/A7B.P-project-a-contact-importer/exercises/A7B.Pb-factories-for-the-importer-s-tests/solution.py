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


# ---- test helpers -------------------------------------------------------

import itertools

_numbers = itertools.count(1)


def make_row(**overrides):
    """A valid CSV row (a dict of strings) with a unique email. Unknown fields raise TypeError."""
    unknown = set(overrides) - set(COLUMNS)
    if unknown:
        raise TypeError(f"make_row() got unknown fields: {', '.join(sorted(unknown))}")
    n = next(_numbers)
    row = {"name": f"Person {n}", "email": f"person{n}@example.com", "phone": f"555{n:07d}"}
    row.update(overrides)
    return row


def to_csv(rows, columns=COLUMNS):
    """CSV text with a header, correctly quoted."""
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(columns), extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


if __name__ == "__main__":
    print(import_contacts(to_csv([make_row(), make_row(name="Lima, Ana"), make_row(phone="12")])))
