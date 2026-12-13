ages = {"Ana": 31, "Ben": 27}


def age_check_first(name):
    if name in ages.values():
        return ages[name]
    return None


def age_ask_forgiveness(name):
    try:
        return ages[name]
    except KeyError:
        return None


print(age_check_first("Ana"), age_ask_forgiveness("Ana"))
