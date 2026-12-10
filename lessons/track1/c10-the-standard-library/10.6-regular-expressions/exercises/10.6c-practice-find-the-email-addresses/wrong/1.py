import re
def find_emails(text):
    return re.findall(r"\S+@\S+", text)
