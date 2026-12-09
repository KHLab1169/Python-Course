# Guest check

Keep a list of invited names. Ask for a name and print True or False: whether that person is on the list. Also print how many guests there are and the alphabetically first and last names.

## Hints

- name in guests gives True or False, and print() can show that directly.
- len(guests) counts the names.
- min and max on a list of strings give the alphabetically first and last names.

## Explanation

in checks every item for you and answers True or False. Strings compare letter by letter, so min and max find the alphabetical ends of the list. Watch out for capitals: 'ben' is not the same as 'Ben', and capital letters sort before lowercase ones.
