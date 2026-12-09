# --- chat_commands.py ---
import asyncio
import sys

PORT = 5005
HELP = "Commands: /who  /nick NAME  /quit"


class User:
    def __init__(self, writer, name):
        self.writer, self.name = writer, name

    def send(self, message):
        self.writer.write((message + "\r\n").encode())


class ChatServer:
    def __init__(self):
        self.users = []

    def names(self):
        return [u.name for u in self.users]

    def broadcast(self, message, skip=None):
        for user in self.users:
            if user is not skip:
                user.send(message)

    # ----- commands: each returns False when the user wants to leave -----
    def do_who(self, user, arg):
        user.send("Here now: " + ", ".join(self.names()))
        return True

    def do_nick(self, user, arg):
        if not arg:
            user.send("Usage: /nick NEWNAME")
        elif arg in self.names():
            user.send(f"Sorry, {arg} is taken.")
        else:
            self.broadcast(f"* {user.name} is now known as {arg}", skip=user)
            user.name = arg
            user.send(f"You are now {arg}.")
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
        user.send(f"Hello {name}. {HELP}")
        self.broadcast(f"* {name} has joined", skip=user)
        try:
            while line := await reader.readline():
                text = line.decode().strip()
                if text.startswith("/"):
                    if not self.run_command(user, text):
                        break
                elif text:
                    self.broadcast(f"{user.name}: {text}", skip=user)
        except ConnectionError:
            pass
        finally:
            self.users.remove(user)
            self.broadcast(f"* {user.name} has left")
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
            ("Ana", "Ana"), ("Ben", "Ben"),
            ("Ben", "/who"),
            ("Ana", "/nick Anabelle"),
            ("Ana", "/dance"),
            ("Ben", "See you"),
            ("Ben", "/quit"),
        ]))
    else:
        asyncio.run(main())
