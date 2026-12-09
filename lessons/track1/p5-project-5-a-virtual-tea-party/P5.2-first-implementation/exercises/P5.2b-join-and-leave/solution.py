# --- chat.py ---
import asyncio
import sys

PORT = 5005


class ChatServer:
    def __init__(self):
        self.users = {}                  # writer -> name, for everyone connected

    def broadcast(self, message, skip=None):
        """Send message to every user except skip."""
        for writer in self.users:
            if writer is not skip:
                writer.write((message + "\r\n").encode())

    async def handle(self, reader, writer):
        writer.write(b"Welcome to the tea party. What is your name?\r\n")
        name = (await reader.readline()).decode().strip() or "Anonymous"
        self.users[writer] = name
        self.broadcast(f"* {name} has joined the party", skip=writer)
        writer.write(f"Hello {name}. People here now: {len(self.users)}\r\n".encode())
        try:
            while line := await reader.readline():      # empty bytes: they left
                text = line.decode().strip()
                if text:
                    self.broadcast(f"{name}: {text}", skip=writer)
        except ConnectionError:
            pass                                        # they vanished suddenly
        finally:                                        # runs however they left
            del self.users[writer]
            self.broadcast(f"* {name} has left the party")
            writer.close()


async def start(port=PORT):
    chat = ChatServer()
    return await asyncio.start_server(chat.handle, "127.0.0.1", port)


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
            ("Ana", "Hi Ben, tea or coffee?"),
            ("Ben", "Tea, obviously."),
            ("Ben", None),
            ("Ana", "Bye then!"),
        ]))
    else:
        asyncio.run(main())
