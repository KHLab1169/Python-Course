messages = [
    {"id": 1, "subject": "Best tea?", "reply_to": None},
    {"id": 2, "subject": "Green, obviously", "reply_to": 1},
    {"id": 3, "subject": "No, black!", "reply_to": 2},
    {"id": 4, "subject": "Lost umbrella", "reply_to": None},
    {"id": 5, "subject": "Rooibos", "reply_to": 1},
]

children = {}
for m in messages:
    children.setdefault(m["reply_to"], []).append(m)

def show(parent=None, depth=0):
    for m in children.get(parent, []):
        print("    " * depth + m["subject"])
        show(m["id"], depth + 1)

show()