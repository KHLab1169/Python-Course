# Second implementation and further ideas

Add commands and rooms.

## Idea

The second implementation adds **commands** and **rooms**. Lines that start with `/` are commands for the server rather than chat: `/nick NewName` changes your name, `/who` lists the people present, `/join kitchen` moves you to another room, `/quit` leaves. Everything else is a normal message, delivered only to people in the same room.

Commands are parsed by splitting the line into the command word and the rest: `"/nick Captain Tea"[1:].partition(" ")` gives `("nick", " ", "Captain Tea")`. A dictionary or method-name dispatch (`getattr(self, "do_" + command, None)`) then picks the right function, the same trick used in projects 1 and 3. Unknown commands get a helpful reply.

To keep track of each person's name and room, give every connection a small `User` object holding its writer, name and room. Broadcasting then filters by room. New rooms need no setup: a room exists as soon as someone joins it.

## How

- If a line starts with `/`, split it into command and argument with `partition(" ")`.
- Dispatch with a dictionary of handlers or `getattr(self, "do_" + cmd, None)`.
- A `User` object holds writer, name and room.
- Broadcast only to users whose `room` matches the sender's.
- Reply to unknown commands with the list of valid ones.

## Common mistakes

**Treating a command as a chat message.** Check for `/` first.

**A huge if/elif chain of commands.** Dispatch by name or dictionary, so new commands are new methods.

**Mixing networking into the command logic.** Keep the logic testable without sockets.

## Key points

- Lines starting with `/` are commands; `partition` splits command and argument.
- Dispatch commands with `getattr` or a dictionary.
- A User object holds each person's name and room; broadcasts filter by room.
- Keep chat logic separate from networking so it can be tested.
