# Examples for P10.2

## Worked example: Checking for collisions with Rect

Rect does the collision maths for you, so you never compare corners by hand. pygame also prints a short welcome line when it is imported; it is left out of the output here.

## Example 1: Rectangles and collisions

Rect works without a window, which makes the game logic testable. The first rock overlaps the player, the second is far away, and the third ends exactly where the player begins (its bottom is the player's top, 280): rectangles that merely touch do not count as colliding. `move_ip` moves a rectangle in place.

## Example 2: One game, played by a script

With a fixed seed, the same rocks fall every time, so each run is reproducible: standing still, running left and weaving give different but repeatable results. The logic is all here; the real game adds drawing and reads the moves from the keyboard.
