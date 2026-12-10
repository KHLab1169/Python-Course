# todo_v1.py: the quickest version that works.
todos = []
while True:
    command = input("add, list or quit? ")
    if command == "add":
        todos.append(input("What needs doing? "))
    elif command == "list":
        for item in todos:
            print("-", item)
    elif command == "quit":
        break

# Three things to improve:
# 1. The list disappears when the program ends: save it to a file.
# 2. Nothing can be marked as done: add a "done" command that removes an item by number.
# 3. The list has no numbers, and "Add" or " add " are not understood:
#    number the items and tidy up what the user types.
#
# Sample run:
# add, list or quit? add
# What needs doing? Buy tea
# add, list or quit? add
# What needs doing? Call Grace
# add, list or quit? list
# - Buy tea
# - Call Grace
# add, list or quit? quit
