import re


def signup_errors(form):
    """Every problem with a signup form, as "field: problem" strings, in field order. [] means valid."""
    errors = []
    email = form.get("email")
    if not isinstance(email, str) or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        errors.append("email: must be an address like name@example.com")
    age = form.get("age")
    if not isinstance(age, int) or isinstance(age, bool):
        errors.append("age: must be a whole number")
    if isinstance(age, (int, float)) and not 13 <= age <= 120:
        errors.append("age: must be between 13 and 120")
    password = form.get("password")
    if not isinstance(password, str) or len(password) < 12:
        errors.append("password: must be at least 12 characters")
    elif password.lower() == (email or "").lower():
        errors.append("password: must not be the same as the email")
    for field in sorted(set(form) - {"email", "age", "password"}):
        errors.append(f"{field}: unknown field")
    return errors


if __name__ == "__main__":
    print(signup_errors({"email": "sam.example.com", "age": 9, "password": "hunter2", "admin": True}))
