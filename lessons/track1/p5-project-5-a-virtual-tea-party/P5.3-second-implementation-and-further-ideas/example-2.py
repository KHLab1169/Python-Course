class User:
    def __init__(self, name):
        self.name, self.room, self.inbox = name, "lobby", []

class Chat:
    def __init__(self):
        self.users = []

    def send(self, user, line):
        if line.startswith("/"):
            command, _, arg = line[1:].partition(" ")
            handler = getattr(self, "do_" + command, None)
            if handler is None:
                user.inbox.append("commands: /nick NAME, /join ROOM, /who")
            else:
                handler(user, arg.strip())
        else:
            for other in self.users:
                if other is not user and other.room == user.room:
                    other.inbox.append(f"{user.name}: {line}")

    def do_nick(self, user, arg):
        user.name = arg or user.name

    def do_join(self, user, arg):
        user.room = arg or "lobby"

    def do_who(self, user, arg):
        user.inbox.append(", ".join(u.name for u in self.users if u.room == user.room))

chat = Chat()
ada, ben, cy = User("Ada"), User("Ben"), User("Cy")
chat.users += [ada, ben, cy]
chat.send(cy, "/join kitchen")
chat.send(ada, "/nick Countess")
chat.send(ada, "hello, lobby!")
chat.send(cy, "anyone in the kitchen?")
chat.send(ben, "/who")
chat.send(ben, "/dance")
for u in (ada, ben, cy):
    print(u.name, u.room, u.inbox)