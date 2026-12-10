def set_age(age):
    if not isinstance(age, int):
        raise TypeError(f"age must be a whole number, not {type(age).__name__}")
    if age < 0:
        raise ValueError(f"age cannot be negative: {age}")
    return age


print(set_age(30))       # 30

# Each of these stops the program with an error message:
# set_age(-5)     ->  ValueError: age cannot be negative: -5
# set_age("30")   ->  TypeError: age must be a whole number, not str