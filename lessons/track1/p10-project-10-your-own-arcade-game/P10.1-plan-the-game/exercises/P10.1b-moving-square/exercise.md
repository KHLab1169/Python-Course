# Moving square

Draw a square that moves left and right with the arrow keys.

## Hints

- Represent the square with a pygame.Rect. Its x, y, left, right and midbottom attributes make positioning easy.
- pygame.key.get_pressed() returns which keys are held down. If keys[pygame.K_LEFT] is true, subtract from player.x; for K_RIGHT, add.
- player.clamp_ip(screen.get_rect()) pushes the Rect back inside the screen if it has moved past an edge. Draw it each frame with pygame.draw.rect.

## Explanation

Checking get_pressed every frame gives smooth movement for as long as a key is held, whereas KEYDOWN events arrive only once per press. Putting the movement in its own function keeps the loop short and makes the rule easy to test without opening a window. clamp_ip changes the Rect in place, which is what the _ip ending means.

## Checklist

- Draw a square that moves left and right with the arrow keys
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
