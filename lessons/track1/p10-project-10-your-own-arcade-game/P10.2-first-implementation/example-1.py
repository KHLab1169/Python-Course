import pygame

player = pygame.Rect(200, 280, 40, 40)
rocks = [pygame.Rect(210, 265, 30, 30), pygame.Rect(400, 100, 30, 30), pygame.Rect(240, 250, 30, 30)]

print(player.top, player.bottom, player.centerx)
print([player.colliderect(r) for r in rocks])
print(player.collidelist(rocks), "- index of the first rock that hits")
rocks[0].move_ip(0, 100)
print(rocks[0], "after moving down 100")