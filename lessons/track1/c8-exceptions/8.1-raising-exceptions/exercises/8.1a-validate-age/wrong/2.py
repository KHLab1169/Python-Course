def set_age(age):
    if not isinstance(age, int):
        return "age must be a whole number"
    if age < 0:
        return "age cannot be negative"
    return age


print(set_age(30))
