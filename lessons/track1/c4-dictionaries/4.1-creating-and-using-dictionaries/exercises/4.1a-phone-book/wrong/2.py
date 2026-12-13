phone_book = {
    'Alice': '514-555-0101',
    'Bob': '514-555-0177',
    'Chloe': '438-555-0142',
}
name = input('Whose number do you want? ').strip()
print(name in phone_book)
