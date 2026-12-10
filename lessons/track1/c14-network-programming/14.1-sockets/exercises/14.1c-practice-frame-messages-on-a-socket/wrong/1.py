def encode(message):
    return len(message).to_bytes(4, "big") + message.encode("utf-8")


def decode(buffer):
    messages = []
    while len(buffer) >= 4:
        size = int.from_bytes(buffer[:4], "big")
        if len(buffer) < 4 + size:
            break
        messages.append(buffer[4 : 4 + size].decode("utf-8"))
        buffer = buffer[4 + size :]
    return messages, buffer
