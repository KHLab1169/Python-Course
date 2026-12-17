# Join and leave

Announce when someone joins or leaves the chat.

Put the name of the person in both announcements.

## Hints

- Send a join message to everyone else straight after you store the new user's name.
- Put the reading loop inside try and the clean-up inside finally, so the leave message is sent whether the user typed nothing more, closed the window, or lost the connection.
- In finally, remove the user before broadcasting the leave message, so you do not write to the connection that just closed.

## Explanation

finally runs however the loop ends, which is exactly when 'has left' should be announced. Catching ConnectionError covers people whose connection drops suddenly instead of closing cleanly. Removing the user first matters: writing to a closed connection is a classic way for one leaving user to crash everyone else's session.

## Checklist

- Announce when someone joins or leaves the chat
- Everyone else sees a join message when someone arrives
- The leave message is sent from a finally block, also when a connection drops suddenly
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
