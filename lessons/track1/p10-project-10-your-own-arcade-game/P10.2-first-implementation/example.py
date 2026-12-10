import pygame

player = pygame.Rect(200, 500, 50, 50)          # x, y, width, height
rocks = [pygame.Rect(210, 480, 30, 30), pygame.Rect(400, 100, 30, 30)]

print(player.colliderect(rocks[0]))   # do these two overlap?
print(player.collidelist(rocks))      # position of the first overlap, or -1
for rock in rocks:
    rock.y += 40                      # everything falls 40 pixels
print([rock.top for rock in rocks])
print(player.collidelist(rocks[1:]))  # the second rock is nowhere near
