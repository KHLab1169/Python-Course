# Broadcast

Keep track of connected users and send every line one user types to all the others, with the sender's name in front.

As in P5.1a, the first line someone types is their name. Every line after that is a message. The sender doesn't get a copy of their own line.

## Hints

- Keep a dictionary in a ChatServer object that maps each writer to the user's name. Make handle a method so it can reach that dictionary through self.
- After asking for the name, loop with while line := await reader.readline(): and send each message to every writer except the sender's own.
- When the loop ends, the user has left: remove their writer from the dictionary so you never write to a closed connection.

## Explanation

One ChatServer object is shared by every connection, so they all see the same users dictionary; that shared state is what makes it a chat instead of separate conversations. Skipping the sender avoids echoing their own words back. The demo reuses chat_demo.py from P5.1a; run python chat.py and connect with nc from several terminals to try it for real.

## Checklist

- Keep track of connected users and send every line one user types to all the others, with the sender's name in front
- Every line goes to all the other users with the sender's name in front, but not back to the sender
- A user who leaves is removed, and the others keep chatting
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
