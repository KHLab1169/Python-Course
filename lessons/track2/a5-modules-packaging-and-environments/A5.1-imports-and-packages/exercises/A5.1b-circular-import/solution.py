# --- broken/models.py ---
from validators import validate_email   # models -> validators


class User:
    def __init__(self, email):
        self.email = validate_email(email)

# --- broken/validators.py ---
from models import User                 # validators -> models: a cycle


def validate_email(email):
    if "@" not in email:
        raise ValueError(f"bad email: {email}")
    return email


def validate_user(obj):
    return isinstance(obj, User)

# --- broken/main.py ---
import models
# Python 3.12: ImportError: cannot import name 'User' from partially
#   initialized module 'models' (most likely due to a circular import)
# Python 3.13 says: cannot import name 'User' from 'models'
#   (consider renaming ... if it has the same name as a library ...)

# --- fix1/emails.py ---
# Fix 1: move the shared function into a module that imports nothing local.
def validate_email(email):
    if "@" not in email:
        raise ValueError(f"bad email: {email}")
    return email

# --- fix1/models.py ---
from emails import validate_email


class User:
    def __init__(self, email):
        self.email = validate_email(email)

# --- fix1/validators.py ---
from models import User


def validate_user(obj):
    return isinstance(obj, User)

# --- fix1/main.py ---
from models import User
from validators import validate_user

print("fix1:", validate_user(User("ada@example.com")))

# --- fix2/models.py ---
# Fix 2: keep the files, but import the module and look names up later.
from validators import validate_email


class User:
    def __init__(self, email):
        self.email = validate_email(email)

# --- fix2/validators.py ---
import models   # binds the (partly loaded) module object; no name lookup yet


def validate_email(email):
    if "@" not in email:
        raise ValueError(f"bad email: {email}")
    return email


def validate_user(obj):
    return isinstance(obj, models.User)   # looked up when called

# --- fix2/main.py ---
import models
import validators

print("fix2:", validators.validate_user(models.User("ada@example.com")))
