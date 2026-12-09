# Plan the game

Pick a simple idea (dodge falling objects), set up pygame, and learn the game loop: handle events, update, draw.

## Idea

The last project is an **arcade game**. Pick something small enough to finish: the player dodges objects falling from the top of the screen, and the game ends when one hits. A finished simple game teaches far more than an ambitious one abandoned halfway. The game uses **pygame**, the popular game library (`pip install pygame`).

Every game is built around the **game loop**, which runs many times per second. Each pass does three things in order: **handle events** (key presses, the window's close button), **update** the game state (move the player and the objects, check for collisions), and **draw** everything at its new position, then show the finished frame. A clock caps the loop at a steady rate, such as 60 frames per second, so the game runs at the same speed on every computer.

Separating update from draw is the key idea. The state (positions, speeds, score) is ordinary data that you can update and test without a screen. Drawing just turns that state into a picture.

## How

- `pygame.init()`, `screen = pygame.display.set_mode((width, height))`, `clock = pygame.time.Clock()`.
- Loop: `for event in pygame.event.get()` (quit on `pygame.QUIT`), update, draw, `pygame.display.flip()`, `clock.tick(60)`.
- `pygame.key.get_pressed()` tells which keys are held down, for smooth movement.
- Screen coordinates: (0, 0) is the top left; y grows downwards.
- Keep the state in plain variables or objects so update logic can be tested.

## Common mistakes

**Not handling the QUIT event.** The window cannot be closed. Always check for it.

**No clock.** The game runs at different speeds on different computers. Use `clock.tick(60)`.

**Drawing without `display.flip()`.** Nothing appears on screen. Flip once per frame, after drawing.

## Key points

- Choose a small game you can finish.
- The game loop: handle events, update, draw, then flip and tick.
- `key.get_pressed()` gives smooth movement; a clock keeps a steady speed.
- Keep update logic separate from drawing so it can be tested.
