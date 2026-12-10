# Falling objects

Make objects fall from random positions and end the game when one hits the player.

## Hints

- Keep the rocks in a list of Rects. Count frames, and every 30 frames append a new Rect at a random x just above the top of the screen.
- Each frame, move every rock down a few pixels and keep only the ones whose top is still above the bottom of the screen.
- player.collidelist(rocks) returns -1 when the player touches no rock. Anything else means a hit: end the loop.

## Explanation

Splitting the work into spawn_rock, update_rocks and move_player keeps the main loop readable: each pass handles events, updates the world and draws it. Removing rocks that leave the screen stops the list growing forever and slowing the game down. Using frame % SPAWN_EVERY == 0 to time new rocks ties their arrival to the frame rate set by clock.tick.

## Checklist

- Make objects fall from random positions and end the game when one hits the player
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
