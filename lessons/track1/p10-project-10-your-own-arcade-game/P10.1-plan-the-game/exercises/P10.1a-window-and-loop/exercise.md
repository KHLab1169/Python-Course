# Window and loop

Open a pygame window with a game loop that quits cleanly when the window is closed.

## Hints

- Call pygame.init(), create the window with pygame.display.set_mode((width, height)) and make a pygame.time.Clock().
- Inside a while loop, go through pygame.event.get() and stop when an event's type is pygame.QUIT. Also stop on a KEYDOWN event whose key is pygame.K_ESCAPE.
- At the end of each pass, fill the screen, call pygame.display.flip() and clock.tick(60). Call pygame.quit() after the loop.

## Explanation

The loop keeps the window alive: each pass empties the queue of events, redraws and shows the picture. clock.tick(60) makes the game run at the same speed on fast and slow computers. If you forget to handle pygame.QUIT, the close button does nothing and the window seems frozen.

## Checklist

- Open a pygame window with a game loop that quits cleanly when the window is closed
- Closing the window and pressing Escape both end the program cleanly
- The loop runs at a fixed rate with clock.tick
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
