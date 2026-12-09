import pygame

pygame.init()
screen = pygame.display.set_mode((480, 320))     # width, height in pixels
pygame.display.set_caption("Bouncing ball")
clock = pygame.time.Clock()

x, y = 240, 160          # where the ball is
dx, dy = 4, 3            # how far it moves each frame
running = True
while running:
    # 1. Handle events: things the player did
    for event in pygame.event.get():
        if event.type == pygame.QUIT:            # the window's close button
            running = False
    # 2. Update: move the ball and bounce off the edges
    x, y = x + dx, y + dy
    if x < 15 or x > 465:
        dx = -dx
    if y < 15 or y > 305:
        dy = -dy
    # 3. Draw: paint the whole picture, then show it
    screen.fill("navy")
    pygame.draw.circle(screen, "gold", (x, y), 15)
    pygame.display.flip()
    clock.tick(60)       # wait so the loop runs at most 60 times a second
pygame.quit()
