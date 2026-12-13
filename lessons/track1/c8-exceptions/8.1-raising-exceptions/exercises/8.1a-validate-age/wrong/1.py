def set_age(age):
    if not isinstance(age, int):
        raise ValueError(f"age must be a whole number, not {type(age).__name__}")
    if age < 0:
        raise ValueError(f"age cannot be negative: {age}")
    return age


print(set_age(30))
