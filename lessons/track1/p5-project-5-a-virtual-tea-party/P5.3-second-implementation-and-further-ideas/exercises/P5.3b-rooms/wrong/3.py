# --- chat_rooms.py ---
import asyncio
import sys

PORT = 5005
HELP = "Commands: /who  /nick NAME  /join ROOM  /rooms  /quit"


class User:
    def __init__(self, writer, name):
        self.writer, self.name, self.room = writer, name, "lobby"

    def send(self, message):
        self.writer.write((message + "\r\n").encode())


class ChatServer:
    def __init__(self):
        self.users = []

    def names(self):
        return [u.name for u in self.users]

    def broadcast(self, room, message, skip=None):
        for user in self.users:
            if user.room == room and user is not skip:
                user.send(message)

    # ----- commands: each returns False when the user wants to leave -----
    def do_who(self, user, arg):
        here = [u.name for u in self.users if u.room == user.room]
        user.send(f"In {user.room}: " + ", ".join(here))
        return True

    def do_nick(self, user, arg):
        if not arg:
            user.send("Usage: /nick NEWNAME")
        elif arg in self.names():
            user.send(f"Sorry, {arg} is taken.")
        else:
            self.broadcast(user.room, f"* {user.name} is now known as {arg}", skip=user)
            user.name = arg
            user.send(f"You are now {arg}.")
        return True

    def do_join(self, user, arg):
        room = arg or "lobby"
        self.broadcast(user.room, f"* {user.name} went to {room}", skip=user)
        self.broadcast(user.room, f"* {user.name} has joined {room}", skip=user)
        user.room = room
        user.send(f"You are in {room}.")
        return True

    def do_rooms(self, user, arg):
        rooms = sorted({u.room for u in self.users})
        user.send("Rooms: " + ", ".join(rooms))
        return True

    def do_quit(self, user, arg):
        user.send("Goodbye!")
        return False

    def run_command(self, user, text):
        command, _, arg = text[1:].partition(" ")
        method = getattr(self, "do_" + command.lower(), None)
        if method is None:
            user.send(f"Unknown command /{command}. {HELP}")
            return True
        return method(user, arg.strip())

    async def handle(self, reader, writer):
        writer.write(b"Welcome to the tea party. What is your name?\r\n")
        name = (await reader.readline()).decode().strip() or "Anonymous"
        while name in self.names():
            name += "_"
        user = User(writer, name)
        self.users.append(user)
        user.send(f"Hello {name}, you are in the lobby. {HELP}")
        self.broadcast(user.room, f"* {name} has joined lobby", skip=user)
        try:
            while line := await reader.readline():
                text = line.decode().strip()
                if text.startswith("/"):
                    if not self.run_command(user, text):
                        break
                elif text:
                    self.broadcast(user.room, f"{user.name}: {text}", skip=user)
        except ConnectionError:
            pass
        finally:
            self.users.remove(user)
            self.broadcast(user.room, f"* {user.name} has left")
            writer.close()


async def start(port=PORT):
    return await asyncio.start_server(ChatServer().handle, "127.0.0.1", port)


async def main():
    server = await start()
    print(f"Chat running. Connect with:  nc 127.0.0.1 {PORT}")
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    if "--demo" in sys.argv:
        import chat_demo
        asyncio.run(chat_demo.run(start, [
            ("Ana", "Ana"), ("Ben", "Ben"), ("Cy", "Cy"),
            ("Cy", "/join garden"),
            ("Ana", "Is Cy gone?"),
            ("Cy", "Lovely out here."),
            ("Ben", "/rooms"),
            ("Ben", "/join garden"),
            ("Ben", "/who"),
        ]))
    else:
        asyncio.run(main())
