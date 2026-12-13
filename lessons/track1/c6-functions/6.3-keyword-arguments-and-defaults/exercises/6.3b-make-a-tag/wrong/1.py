def tag(text, name='p'):
    return f'<{name}>{text}<{name}>'


print(tag('Hello'))
