def initials(full_name):
    """Return the initials of full_name, like A.K.L."""
    return "".join(word[0].upper() + "." for word in full_name.split())
