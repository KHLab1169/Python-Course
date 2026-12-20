import csv
import io
from dataclasses import dataclass


@dataclass(frozen=True)
class Contact:
    name: str
    email: str
    phone: str  # digits only, or "" when not given


def import_contacts(text):
    contacts = [Contact(row["name"], row["email"], row["phone"]) for row in csv.DictReader(io.StringIO(text))]
    return contacts, []
