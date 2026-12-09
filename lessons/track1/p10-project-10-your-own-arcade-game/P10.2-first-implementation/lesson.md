# First implementation

A playable game with a player, falling objects and collisions.

## Idea

The first implementation makes the game playable: a player at the bottom moving left and right, rocks falling from random positions at the top, a score for every rock dodged, and game over when a rock hits the player. pygame's **Rect** does most of the geometry: a rectangle with `x`, `y`, `width`, `height`, handy properties like `top`, `bottom` and `centerx`, and `colliderect` to check whether two rectangles overlap.

Structure the code as small functions or classes: `spawn_rock` adds a rock at a random x, `update_rocks` moves them down and removes the ones that left the screen (adding to the score), `hit` checks for a collision. The game loop then reads like a description of the game.

The `random` module makes each game different. To test or debug, call `random.seed(n)` first: the "random" sequence is then the same every time, so a bug can be reproduced.

## How

- `pygame.Rect(x, y, w, h)`; `rect.move_ip(dx, dy)` moves it; `rect.colliderect(other)` checks overlap.
- Spawn rocks at `random.randrange(0, width - size)` above the top of the screen.
- Each frame: move rocks down, remove those below the screen, add one point per removed rock.
- Game over when any rock collides with the player.
- Draw text with `font.render(text, True, colour)` and `screen.blit(image, position)`.

## Common mistakes

**Never removing rocks that left the screen.** The list grows forever and the game slows down.

**Removing items from a list while looping over it.** Some get skipped. Build a new list instead.

**Unrepeatable bugs.** Call `random.seed(n)` while testing so every run is the same.

## Key points

- `pygame.Rect` handles positions, movement and collisions.
- Spawn, move and remove objects each frame; count the ones dodged.
- Small functions make the game loop read like the rules.
- Seed the random generator to reproduce a game exactly.
