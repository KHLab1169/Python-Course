def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


if __name__ == "__main__":
    assert is_leap(1900) is False   # century, not divisible by 400
    assert is_leap(2000) is True    # divisible by 400
    assert is_leap(2024) is True
    assert is_leap(2100) is False
    assert is_leap(2023) is False
    print("all leap year checks pass")