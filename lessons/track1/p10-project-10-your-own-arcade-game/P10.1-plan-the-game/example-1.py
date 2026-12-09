import pygame

pygame.init()
screen = pygame.display.set_mode((480, 320))
pygame.display.set_caption("Move the square")
clock = pygame.time.Clock()
x, y, speed = 220, 140, 4

running = True
while running:
    for event in pygame.event.get():              # 1. events
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()               # 2. update
    x += (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * speed
    y += (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * speed
    x, y = max(0, min(x, 440)), max(0, min(y, 280))
    screen.fill((30, 30, 50))                     # 3. draw
    pygame.draw.rect(screen, (240, 200, 80), (x, y, 40, 40))
    pygame.display.flip()
    clock.tick(60)                                # at most 60 frames per second
pygame.quit()