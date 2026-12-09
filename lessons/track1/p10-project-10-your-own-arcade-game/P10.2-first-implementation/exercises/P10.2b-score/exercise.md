# Score

Count the objects dodged and show the score on screen.

## Hints

- A rock that falls off the bottom has been dodged. Have update_rocks return how many it removed as well as the remaining list.
- Create a font once, before the loop, with pygame.font.Font(None, 36). Each frame, turn the score into an image with font.render and draw it with screen.blit.
- When the player is hit, draw a Game over message, flip, wait a moment with pygame.time.wait, and then end the loop.

## Explanation

Text in pygame is drawn as a picture: render makes an image of the words and blit copies it onto the screen. get_rect(center=...) centres that image without any arithmetic. Creating the font inside the loop is a common slow-down; making it once is enough. Showing the final message before quitting gives the player a moment to see what happened.

## Checklist

- Count the objects dodged and show the score on screen
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
