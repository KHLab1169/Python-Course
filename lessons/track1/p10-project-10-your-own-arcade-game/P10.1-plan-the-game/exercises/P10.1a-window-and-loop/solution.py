import pygame

pygame.init()
screen = pygame.display.set_mode((480, 640))
pygame.display.set_caption("Dodge")
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:      # close button clicked
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False                # Escape quits too

    screen.fill((20, 24, 40))              # a dark blue background (red, green, blue)
    pygame.display.flip()                  # show what was drawn
    clock.tick(60)

pygame.quit()                              # close the window properly
