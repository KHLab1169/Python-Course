def tag(text, name='paragraph'):
    return f'<{name}>{text}</{name}>'


print(tag('Hello'))
