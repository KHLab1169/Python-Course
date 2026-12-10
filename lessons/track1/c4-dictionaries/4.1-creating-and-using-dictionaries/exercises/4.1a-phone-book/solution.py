# A dictionary maps each name (the key) to a phone number (the value)
phone_book = {
    'Alice': '514-555-0101',
    'Bob': '514-555-0177',
    'Chloe': '438-555-0142',
}

# Ask for a name and remove any spaces typed around it
name = input('Whose number do you want? ').strip()

# get gives the number, or the message when the name is not a key
print(phone_book.get(name, 'Sorry, I have no number for ' + name))

# Sample run:
# Whose number do you want? Bob
# 514-555-0177
