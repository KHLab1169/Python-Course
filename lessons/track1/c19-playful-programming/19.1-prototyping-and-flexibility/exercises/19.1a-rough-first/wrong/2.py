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
