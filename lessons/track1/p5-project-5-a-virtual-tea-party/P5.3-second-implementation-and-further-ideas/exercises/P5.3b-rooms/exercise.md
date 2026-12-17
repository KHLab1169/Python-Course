# Rooms

Add /join room so users see only messages from people in the same room.

Everyone starts in the same room, the lobby. `/join garden` tells the old room that the person left and the new room that they arrived.

## Hints

- Give each User a room attribute that starts as 'lobby'.
- Change broadcast so it takes a room and only sends to users in that room. Every call that sends a message passes the sender's room.
- /join ROOM tells the old room the user left, changes user.room, then tells the new room they arrived. A /rooms command can list the rooms in use with a set comprehension.

## Explanation

Rooms are just a label on each user; nothing new has to be created when someone joins an empty room, and a room disappears when nobody has that label any more. Filtering inside broadcast keeps every other part of the program unchanged. A common slip is announcing the arrival before changing user.room, which tells the old room instead of the new one.

## Checklist

- Add /join room so users see only messages from people in the same room
- Users only see messages from people in the same room
- /join tells the old room the user left and the new room they arrived
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
