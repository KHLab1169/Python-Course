def parse_age(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("age must be a whole number")
    age = int(text)
    if age > 150:
        raise ValueError("age must be between 0 and 150")
    return age
