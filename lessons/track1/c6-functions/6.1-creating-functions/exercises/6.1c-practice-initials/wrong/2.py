def initials(full_name):
    return "".join(w[0] + "." for w in full_name.split())
