def handle(event):
    # Return a message, for example:
    #   ('move', 3, 4)                      -> "move to (3, 4)"
    #   ('move', -1, 4)                     -> "rejected: negative coordinates"
    #   {'type': 'click', 'pos': (10, 20)} -> "click at (10, 20)"
    #   anything else                      -> "unknown event"
    match event:
        case _:
            return "unknown event"
