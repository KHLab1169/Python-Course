def set_volume(level):
    if not isinstance(level, int):
        raise TypeError(f"level must be a whole number, not {type(level).__name__}")
    if not 0 <= level <= 100:
        raise ValueError(f"level must be between 0 and 100, got {level}")
    return f"volume set to {level}"

print(set_volume(40))
print(set_volume(150))      # raises: the program stops here
print("this line never runs")