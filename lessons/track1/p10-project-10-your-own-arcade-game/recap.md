# Recap: Project 10: Your own arcade game

## Summary

- Every game is a loop of three steps: handle events, update the world, draw it.
- pygame.Rect handles positions, movement limits and collisions for you.
- get_pressed suits held keys; KEYDOWN events suit single presses like starting or restarting.
- A state variable lets one loop show a start screen, the game and a game over screen.
- Small functions for spawning, scoring, levels and saving keep the game easy to test and tune.

## Functions

| Call | What it does |
| --- | --- |
| pygame.init(), pygame.quit() | Starts and shuts down pygame. |
| pygame.display.set_mode((w, h)) | Opens the game window. |
| pygame.event.get() | Returns everything the player did since the last frame. |
| pygame.key.get_pressed() | Which keys are held down right now. |
| pygame.time.Clock(), clock.tick(fps) | Keeps the game running at a steady speed. |
| pygame.Rect(x, y, w, h) | A rectangle for positions and collisions. |
| rect.colliderect / collidelist | Checks for overlaps with one or many Rects. |
| rect.clamp_ip(bounds) | Keeps a Rect inside an area. |
| pygame.draw.rect / circle | Draws simple shapes. |
| pygame.font.Font(None, size), font.render | Turns text into an image you can draw. |
| screen.blit(image, position) | Draws one image onto another. |
| pygame.display.flip() | Shows the finished frame. |

## Next

That is the last project and the end of the path. Keep your reviews going, then pick a project of your own and build it using what you practised here.

## Explore further

- Replace the rectangles with images loaded by pygame.image.load.
- Add sound effects with pygame.mixer for hits and new levels.
- Add a power-up that slows the rocks for a few seconds.
- Keep a top-five table of scores with names in a JSON file.
- Package the game with PyInstaller (chapter 18) so friends can play without installing Python.
