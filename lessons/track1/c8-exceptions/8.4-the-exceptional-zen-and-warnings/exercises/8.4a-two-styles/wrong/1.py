ages = {"Ana": 31, "Ben": 27}


def age_check_first(name):
    if name in ages:
        return ages[name]
    return None


def age_ask_forgiveness(name):
    return ages[name]


print(age_check_first("Ana"), age_ask_forgiveness("Ana"))
