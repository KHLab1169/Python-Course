ages = {"Ana": 31, "Ben": 27}


def age_check_first(name):
    # Look before you leap
    if name in ages:
        return ages[name]
    return None


def age_ask_forgiveness(name):
    # Easier to ask forgiveness than permission
    try:
        return ages[name]
    except KeyError:
        return None


for name in ["Ana", "Zoe"]:
    print(name, age_check_first(name), age_ask_forgiveness(name))

# For dictionaries there is also a built-in shortcut:
print(ages.get("Zoe"))       # None

# When to use which:
# - Check first when the check is cheap and reads clearly, or when a failure
#   halfway through would leave things in a mess.
# - Try first when success is the usual case, or when checking would mean
#   doing the work twice (opening a file, converting text to a number).