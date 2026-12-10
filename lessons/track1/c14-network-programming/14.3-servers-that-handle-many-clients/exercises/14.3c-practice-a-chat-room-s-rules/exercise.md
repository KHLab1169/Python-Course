# Practice: A chat room's rules

A chat server that handles many clients does two jobs: moving bytes between sockets (socketserver or asyncio) and deciding who receives what. Write the second part as a class, so it can be tested without a network.

Specification: class ChatRoom.
- join(name) adds a member and returns a dict mapping each member's name to the list of lines they should receive. The other members get "* NAME joined"; the newcomer gets "Welcome, NAME. Here: A, B" listing the other members alphabetically, or "Welcome, NAME. Here: nobody else". A name already in the room raises ValueError.
- say(name, text) returns the same kind of dict: every other member gets "NAME: TEXT". A text starting with /who sends only the sender a line "Here: " plus all members alphabetically. An unknown name raises KeyError.
- leave(name) removes the member and tells the others "* NAME left".
- Members who should receive nothing are left out of the dict.

Example: after join("ann"), join("bo") returns {"ann": ["* bo joined"], "bo": ["Welcome, bo. Here: ann"]}.

## Hints

- Keep the members in a set. A helper that builds {member: [line]} for everyone except the sender saves repeating yourself.
- In join, take sorted(self.members) before adding the newcomer, so the welcome lists only the others.
- ', '.join(names) or 'nobody else' gives the fallback when the list is empty.

## Explanation

Splitting a server into an I/O layer and a pure rules layer is how networked programs stay testable: the socketserver or asyncio handler reads a line, calls room.say(name, line), and writes each returned line to the matching connection. The same ChatRoom works unchanged whether the I/O layer uses threads (socketserver.ThreadingTCPServer, where you would protect it with a Lock) or asyncio, and its tests run in milliseconds with no ports involved.
