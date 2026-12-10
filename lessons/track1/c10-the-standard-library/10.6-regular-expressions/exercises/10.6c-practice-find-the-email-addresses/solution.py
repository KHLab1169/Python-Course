import re

EMAIL = re.compile(r"[\w.+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}")


def find_emails(text):
    """Return the email addresses in text, in order."""
    return EMAIL.findall(text)
