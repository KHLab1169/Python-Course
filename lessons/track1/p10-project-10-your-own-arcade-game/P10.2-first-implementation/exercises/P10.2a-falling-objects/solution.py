import random
import pygame

WIDTH, HEIGHT = 480, 640
PLAYER_SPEED = 6
ROCK_SIZE = 30
ROCK_SPEED = 5
SPAWN_EVERY = 30          # a new rock every 30 frames (half a second)


def move_player(player, keys):
    if keys[pygame.K_LEFT]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        player.x += PLAYER_SPEED
    player.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))


def spawn_rock():
    """A new rock just above the top edge, at a random x position."""
    x = random.randint(0, WIDTH - ROCK_SIZE)
    return pygame.Rect(x, -ROCK_SIZE, ROCK_SIZE, ROCK_SIZE)


def update_rocks(rocks):
    """Move every rock down and keep only those still on the screen."""
    for rock in rocks:
        rock.y += ROCK_SPEED
    return [rock for rock in rocks if rock.top < HEIGHT]


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge")
    clock = pygame.time.Clock()
    player = pygame.Rect(0, 0, 50, 50)
    player.midbottom = (WIDTH // 2, HEIGHT - 20)
    rocks = []
    frame = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        frame += 1
        if frame % SPAWN_EVERY == 0:
            rocks.append(spawn_rock())
        move_player(player, pygame.key.get_pressed())
        rocks = update_rocks(rocks)
        if player.collidelist(rocks) != -1:      # touching any rock?
            print("Game over!")
            running = False

        screen.fill((20, 24, 40))
        pygame.draw.rect(screen, "orange", player)
        for rock in rocks:
            pygame.draw.rect(screen, "lightgray", rock)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
