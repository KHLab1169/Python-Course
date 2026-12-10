# Examples for P10.1

## Worked example: The game loop: events, update, draw

Every game repeats the same three steps many times a second. The picture is redrawn from scratch each time, which is why the background is filled before the ball is drawn. Install it with pip install pygame-ce: that is the maintained edition, you still write import pygame, and it has ready-made builds for new Python versions (the original pygame package may fail to install on Python 3.14).

## Example 1: The game loop with a moving square

True and False count as 1 and 0, so `keys[RIGHT] - keys[LEFT]` is +1, -1 or 0: one line handles both directions. The `max`/`min` pair keeps the square on the screen. Run this on your own computer after `pip install pygame`; this page cannot open windows.

## Example 2: The update step as plain, testable logic

The update logic needs no window, so it can be checked with prints or tests: ten frames move 40 pixels, holding right stops at 440 (the width minus the player's size), and opposite keys cancel. In the game, the set of keys would come from `pygame.key.get_pressed()`.
