import pygame

WIDTH, HEIGHT = 480, 640
SPEED = 6                                  # pixels per frame


def move_player(player, keys, bounds):
    """Move the player Rect left or right depending on the keys held down."""
    if keys[pygame.K_LEFT]:
        player.x -= SPEED
    if keys[pygame.K_RIGHT]:
        player.x += SPEED
    player.clamp_ip(bounds)                # keep it inside the screen


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge")
    clock = pygame.time.Clock()
    player = pygame.Rect(0, 0, 50, 50)     # x, y, width, height
    player.midbottom = (WIDTH // 2, HEIGHT - 20)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        # get_pressed tells you which keys are held down right now,
        # so holding an arrow key keeps the square moving.
        move_player(player, pygame.key.get_pressed(), screen.get_rect())
        screen.fill((20, 24, 40))
        pygame.draw.rect(screen, "orange", player)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
