def tag(text, name='p'):
    """Wrap text in an HTML tag, a paragraph unless told otherwise."""
    return f'<{name}>{text}</{name}>'

print(tag('Hello'))
print(tag('Big title', 'h1'))
print(tag('important', name='strong'))