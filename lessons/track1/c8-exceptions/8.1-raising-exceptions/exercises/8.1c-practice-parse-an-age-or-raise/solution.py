def parse_age(text):
    """Return text as an age from 0 to 150, or raise ValueError."""
    text = text.strip()
    if not text.lstrip("-").isdigit():
        raise ValueError(f"age must be a whole number, got {text!r}")
    age = int(text)
    if not 0 <= age <= 150:
        raise ValueError(f"age must be between 0 and 150, got {age}")
    return age
