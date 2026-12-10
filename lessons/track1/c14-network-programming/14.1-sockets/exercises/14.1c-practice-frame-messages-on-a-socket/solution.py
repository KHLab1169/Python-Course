def encode(message):
    """Length-prefixed bytes for one message."""
    data = message.encode("utf-8")
    return len(data).to_bytes(4, "big") + data


def decode(buffer):
    """(complete messages, leftover bytes) from the bytes received so far."""
    messages = []
    while len(buffer) >= 4:
        size = int.from_bytes(buffer[:4], "big")
        if len(buffer) < 4 + size:
            break  # the rest of this message has not arrived yet
        messages.append(buffer[4 : 4 + size].decode("utf-8"))
        buffer = buffer[4 + size :]
    return messages, buffer
